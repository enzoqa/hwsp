import { execFile, spawn } from 'node:child_process';
import { once } from 'node:events';
import { promisify } from 'node:util';
import { createWriteStream } from 'node:fs';
import { link, lstat, mkdtemp, rm } from 'node:fs/promises';
import { dirname, join, resolve } from 'node:path';
import { Readable } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import puppeteer from 'puppeteer-core';
import { captureCanvas } from './webcodecs.mjs';

async function runFfmpeg(args, frames) {
  const child = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-nostdin', ...args], {
    stdio: [frames ? 'pipe' : 'ignore', 'inherit', 'inherit'],
  });
  const complete = once(child, 'close').then(([code, signal]) => {
    if (code !== 0) throw new Error(`FFmpeg failed (${signal ?? code}).`);
  });
  try {
    await Promise.all([complete, frames && pipeline(Readable.from(frames), child.stdin)]);
  } catch (error) {
    child.kill();
    await complete.catch(() => {});
    throw error;
  }
}

async function verifyExport(path, { width, height, frames, fps }, hasAudio) {
  const { stdout } = await promisify(execFile)('ffprobe', [
    '-v', 'error', '-show_entries',
    'stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames,duration',
    '-of', 'json', path,
  ]);
  const streams = JSON.parse(stdout).streams;
  const video = streams.find(stream => stream.codec_type === 'video');
  const [numerator, denominator] = (video?.avg_frame_rate ?? '0/1').split('/').map(Number);
  if (video?.codec_name !== 'h264' || video.width !== width || video.height !== height ||
      Number(video.nb_frames) !== frames || numerator / denominator !== fps ||
      !(Math.abs(Number(video.duration) - frames / fps) < 1e-4)) {
    throw new Error('Exported video does not match the frame count, dimensions, or timing of the scene.');
  }
  const audio = streams.find(stream => stream.codec_type === 'audio');
  if (Boolean(audio) !== hasAudio || (audio && audio.codec_name !== 'aac')) {
    throw new Error('Exported audio does not match the requested mix.');
  }
}

async function* capturePage(page, { fps, frames }) {
  for (let i = 0; i < frames; i++) {
    await page.evaluate(t => window.film.renderAt(t), i / fps);
    yield await page.screenshot({ type: 'png' });
  }
}

async function render(url, output, audio) {
  const executablePath = process.env.CHROME_BIN;
  if (!url || !output || !executablePath || !output.endsWith('.mp4')) {
    throw new Error('Set CHROME_BIN and run npm run render -- URL OUTPUT.mp4 [MIX.wav].');
  }
  const mode = process.env.VIDEO_CAPTURE ?? 'screenshots';
  if (!['screenshots', 'webcodecs'].includes(mode)) {
    throw new Error('VIDEO_CAPTURE must be screenshots or webcodecs.');
  }

  const destination = resolve(output);
  const existing = await lstat(destination).catch(error => {
    if (error.code !== 'ENOENT') throw error;
    return undefined;
  });
  if (existing) throw new Error(`Output already exists: ${destination}`);

  const scratch = await mkdtemp(join(dirname(destination), '.hwsp-render-'));
  let browser;
  try {
    browser = await puppeteer.launch({ executablePath, headless: true });
    const page = await browser.newPage();
    let pageError;
    page.on('pageerror', error => { pageError ??= error; });
    const response = await page.goto(url, { waitUntil: 'load' });
    if (!response?.ok()) throw new Error(`Could not load the scene page: ${url}`);
    if (pageError) throw pageError;
    await page.waitForFunction(() => typeof window.film?.renderAt === 'function');
    const spec = await page.evaluate(async () => {
      await window.film.ready;
      await document.fonts.ready;
      const { width, height, fps, frames } = window.film;
      return { width, height, fps, frames };
    });
    const { width, height, fps, frames } = spec;
    if (!Object.values(spec).every(value => Number.isSafeInteger(value) && value > 0) ||
        width % 2 || height % 2) {
      throw new Error('Film needs positive integer width, height, fps and frames. Use even dimensions.');
    }
    await page.setViewport({ width, height, deviceScaleFactor: 1 });

    const mux = [
      ...(audio ? ['-i', resolve(audio)] : []),
      '-map', '0:v:0',
      ...(audio ? ['-map', '1:a:0', '-c:a', 'aac', '-b:a', '192k', '-af', 'apad'] : []),
      '-t', String(frames / fps),
      '-movflags', '+faststart',
    ];
    const temporaryOutput = join(scratch, 'video.mp4');
    if (mode === 'webcodecs') {
      const raw = join(scratch, 'video.h264');
      await pipeline(Readable.from(captureCanvas(page, spec)), createWriteStream(raw));
      await runFfmpeg(['-r', String(fps), '-f', 'h264', '-i', raw, ...mux, '-c:v', 'copy', temporaryOutput]);
    } else {
      await runFfmpeg([
        '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', 'pipe:0',
        ...mux, '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', temporaryOutput,
      ], capturePage(page, spec));
    }
    if (pageError) throw pageError;
    await verifyExport(temporaryOutput, spec, Boolean(audio));
    await link(temporaryOutput, destination);
    console.log(destination);
  } finally {
    try {
      await browser?.close();
    } finally {
      await rm(scratch, { recursive: true, force: true });
    }
  }
}

render(...process.argv.slice(2)).catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
