export async function* captureCanvas(page, { width, height, fps, frames }) {
  await page.evaluate(async ({ width, height, fps }) => {
    const canvas = window.film.canvas;
    if (!canvas || canvas.width !== width || canvas.height !== height) {
      throw new Error('WebCodecs requires window.film.canvas to match the requested frame size.');
    }
    if (!globalThis.VideoEncoder) {
      throw new Error('WebCodecs is unavailable in this browser context. Use screenshots.');
    }

    const config = {
      codec: 'avc1.64002A',
      width,
      height,
      framerate: fps,
      bitrate: Math.max(1_000_000, Math.round(width * height * fps * .24)),
      latencyMode: 'realtime',
      avc: { format: 'annexb' },
    };
    const support = await VideoEncoder.isConfigSupported(config);
    if (!support.supported) throw new Error('H.264 WebCodecs configuration unsupported. Use screenshots.');

    const chunks = [];
    let error;
    const encoder = new VideoEncoder({
      output(chunk) {
        const bytes = new Uint8Array(chunk.byteLength);
        chunk.copyTo(bytes);
        chunks.push(bytes);
      },
      error(reason) {
        error = reason;
      },
    });

    encoder.configure(config);
    window.encodeFilmFrames = async (first, end) => {
      for (let i = first; i < end; i++) {
        while (encoder.encodeQueueSize >= 8 && !error) {
          await new Promise(resolve => setTimeout(resolve, 5));
        }
        if (error) throw error;
        await window.film.renderAt(i / fps);
        const frame = new VideoFrame(canvas, {
          timestamp: Math.round(i * 1_000_000 / fps),
          duration: Math.round((i + 1) * 1_000_000 / fps) - Math.round(i * 1_000_000 / fps),
        });
        try {
          encoder.encode(frame, { keyFrame: i === first });
        } finally {
          frame.close();
        }
      }
      await encoder.flush();
      if (error) throw error;
      if (chunks.length !== end - first) throw new Error('Chrome did not encode every frame. Use screenshots.');
      const batch = new Uint8Array(chunks.reduce((length, bytes) => length + bytes.length, 0));
      let offset = 0;
      for (const bytes of chunks) {
        batch.set(bytes, offset);
        offset += bytes.length;
      }
      chunks.length = 0;
      return batch.toBase64();
    };
  }, { width, height, fps });

  for (let first = 0; first < frames; first += 48) {
    const batch = await page.evaluate(
      (start, end) => window.encodeFilmFrames(start, end),
      first,
      Math.min(first + 48, frames),
    );
    yield Buffer.from(batch, 'base64');
  }
}
