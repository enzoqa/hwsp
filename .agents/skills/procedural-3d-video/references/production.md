# Browser-rendered 3D short

## Start a project and render the sample

The starter has a two-second vertical Three.js scene, a small character with a moving gaze, and a frame exporter. It needs Node.js 22.12 or newer, Chrome or Chromium, Python 3 for the preview server, and FFmpeg on PATH. Use an installed browser compatible with the Puppeteer version.

Copy `assets/starter/` from the skill into a separate project folder. From that folder, install the pinned dependencies and start the loopback preview server.

```sh
npm install
npm run serve
```

In a second shell in that folder, run the exporter. The Chrome path below is for macOS.

```sh
export CHROME_BIN="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
npm run render -- http://127.0.0.1:4173 ./sample.mp4
```

To add the mixed audio track, append its local path after the output path. The exporter pads a short mix with silence and cuts a longer mix to the video runtime. It preserves an existing output file.

Default capture takes a screenshot of each visible frame and pipes PNGs to FFmpeg. For a canvas that already contains the title, captions and overlays, prefix the render command with `VIDEO_CAPTURE=webcodecs` to encode H.264 in Chrome and mux with FFmpeg. This mode requires the installed Chrome to support the requested frame size and frame rate and needs no separate FFmpeg video encode. For a WebGL capture canvas, initialize its context with `preserveDrawingBuffer: true` so the back buffer survives browser compositing. If it reports an unsupported encoder or a browser encoding error, rerun with the default capture. The included example uses 24 fps and an even frame size.

## Make one shot seekable

Replace `scene.mjs` with the film's scene or use its render interface in a separate project. The exporter expects this page contract.

```js
window.film = {
  width: 1080,
  height: 1920,
  fps: 24,
  frames: 2160,
  canvas: document.querySelector("canvas"),
  ready: loadAssets(),       // Optional promise. Resolve after fonts/textures are usable.
  renderAt(seconds) {        // Can return a promise if rendering is asynchronous.
    drawScene(seconds);
  },
};
```

`frames / fps` defines runtime. Draw frame `i` at `i / fps` and keep the final state until the last frame. Work with a fixed-size viewport at device scale 1. Keep scene assets local to the preview project so a render can be repeated.

For live preview, advance the same function from a playback clock. Pause that clock in the export page so it cannot race with offline frame evaluation. In a HyperFrames project, match the root composition's dimensions, frame rate and duration to the film. Call `renderAt(e.detail.time)` on `hf-seek`, and use `e.detail.waitUntil(promise)` if a frame must await asynchronous work. A paused GSAP timeline can handle timed HTML elements. Register that timeline under the root composition ID in `window.__timelines`. Give each animated property a single clock.

## Stage and animate scenes

- Keep character geometry, costume, face and reusable control values in one rig. Define poses by beat and interpolate between them. When a hand holds a pencil or a sheet, animate the prop with the grip or use a shared pose calculation for both.
- Separate the boundary between shots from the movement within each shot. Keep changes in body position, props and wardrobe consistent across the cut unless the story jumps in time. Tune face and shoulder poses at the actual camera angle.
- For a readable object such as an exam score or message, draw typography on a local canvas texture or an HTML overlay. Check the text, camera crop, focus and occlusion at the first relevant frame, mid-shot and the cut out. A fixed asset or pose that looks right in isolation may disappear behind a moving arm.
- If a large set renders slowly, profile a heavy shot. Batch static opaque scenery that shares materials and shadow settings. Keep moving props, character controls and transparent overlays separate so batching preserves the shot.
- Give quiet reactions an intended beginning and end. Use a change of gaze or breathing, then hold long enough to register. Export a representative exchange or reaction before committing to a long render.

## Dialogue, ambience and lip motion

For local Mandarin synthesis, Sherpa-ONNX can run Kokoro's multilingual model. Check the installed model package and its documented Chinese speaker IDs. Its files include the model, voice embeddings, token vocabulary, Chinese lexicon and dictionary, and normalization rules. Generate one WAV for each line. Use a supplied recording when the user requests a real performance. Keep a speaker's voice settings consistent across lines.

Measure each final WAV before assigning subtitle durations and camera beats. Time the animation from the trimmed and adjusted audio, including any silence intended as part of the performance. For an initial mouth animation, compute an amplitude envelope from the final line at about 50 Hz, smooth it, and sample it at export time using the speaker and line offset. This drives mouth opening. Use phoneme timings and mouth shapes if the brief calls for precise articulation.

Mix dialogue, room ambience, foley and music at the same sample rate, preferably 48 kHz. Match paper and utensil sounds to the visible contact. Leave space around the important lines and check the rendered audio as well as the source mix.

## Verify the deliverable

```sh
ffprobe -v error -show_entries 'format=duration:stream=codec_name,width,height,avg_frame_rate,nb_frames,channels' -of json sample.mp4
ffmpeg -v error -xerror -i sample.mp4 -f null -
ffmpeg -hide_banner -i sample.mp4 -map 0:a:0 -af ebur128=peak=true -f null -
```

Run the last command when the film has audio. Decode and inspect frames from the final MP4, particularly the opening, changed shots, key lines and the last beat. For an output with sound, listen to dialogue, pauses and effects against picture when possible, and report if only technical checks were performed. The example clip is silent unless you pass an audio file.
