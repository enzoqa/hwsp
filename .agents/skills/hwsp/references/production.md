# Browser-rendered 3D short

## Opening and pacing

- Start inside the action. Use the first frame to identify the situation through a prop, setting or short label. Let the first line surface a specific question, difficulty or surprising contrast. Skip greetings, opening logos, establishing silence and music-only lead-ins. Play any opening cue under the line.
- For example, show “普通话考试 · 命题说话” and the topic on the test screen while asking “这道题，你能说满三分钟吗？” If the script fixes the first line, start that line over the test screen. Keep the context legible as the scene continues. Avoid inserting a separate question card or adding a shot.
- Check the first three seconds from a new viewer's perspective. Can they tell what the character is doing and why to keep watching without reading the post? If the hook only works in the caption, move the necessary detail into the scene.
- For Mandarin Douyin shorts, default to synchronized Simplified Chinese captions for all speech. At 1080×1920, start with 56–64 px bold white type with a dark outline, up to two lines. Break at natural phrases and leave the right and bottom interaction areas clear.
- When optimizing a long brief, keep one central problem, the moment the character understands it, and a concrete attempt at doing something differently. Cut repeated exposition, extra backstory and duplicated advice first. Time a read-through with natural pauses. Preserve meaningful hesitation, humor and the outcome. Let a flexible cut run slightly longer or finish early instead of speeding up voices or padding the ending.

## Start a project and render the sample

The starter has a two-second vertical Three.js scene, a small character with a moving gaze, and a frame exporter. It needs Node.js 22.12 or newer, Chrome or Chromium, Python 3 for the preview server, and FFmpeg plus ffprobe on PATH. Use an installed browser compatible with the Puppeteer version.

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

To add the mixed audio track, append its local path after the output path. The exporter pads a short mix with silence and cuts a longer mix to the video runtime. Choose an existing output directory on a filesystem that supports hard links. The exporter checks the completed MP4 and publishes it atomically, preserving any existing output.

Default capture takes a screenshot of each visible frame and pipes PNGs to FFmpeg. For a canvas that already contains the title, captions and overlays, prefix the render command with `VIDEO_CAPTURE=webcodecs` to encode H.264 in Chrome and mux with FFmpeg. This mode requires the installed Chrome to support the requested frame size and frame rate and needs no separate FFmpeg video encode. For a WebGL capture canvas, initialize its context with `preserveDrawingBuffer: true` so the back buffer survives browser compositing. If it reports an unsupported encoder or a browser encoding error, rerun with the default capture. Use even dimensions for either mode. The included example uses 24 fps.

To reproduce the original fast path with titles and captions, create an `OffscreenCanvas(width, height)` and set `window.film.canvas` to it. Inside `renderAt(t)`, draw the Three.js scene, copy its WebGL canvas into the offscreen canvas with `drawImage`, then draw the grade, title and subtitle for time `t` on its 2D context. The exporter will encode that complete frame. Keep the screenshot mode for compositions that show their titles or subtitles in the page DOM.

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

- For the HWSP look, stage stylized 3D cartoon characters in modeled sets with visible depth, soft lighting and shadows. Use consistent character proportions, rounded shapes and readable expressions. Keep props, hands and eyelines grounded in the 3D scene. The starter demonstrates rendering and timing. Use a character-and-set preview at the delivery crop to judge the film's actual look, matching a previous film when the user names one as a reference.
- Keep character geometry, costume, face and reusable control values in one rig. Define poses by beat and interpolate between them. When a hand holds a pencil or a sheet, animate the prop with the grip or use a shared pose calculation for both.
- Separate the boundary between shots from the movement within each shot. Keep changes in body position, props and wardrobe consistent across the cut unless the story jumps in time. Tune face and shoulder poses at the actual camera angle.
- When the story enters a character's thoughts, memory or imagination, tie the entry to a visible or audible cue in the current scene. A push toward the character with classroom ambience fading into the imagined space can establish the shift. Bring viewers back through a cue they already recognize, such as the test broadcast or the unfinished page. Review the two cuts in sequence with sound and check that the change of setting reads on first viewing. Time any English text or translation to the intended reveal.
- Show the cause of a character's decision in a preceding beat. For example, show the student exhausted after finishing homework before they choose a smaller review task, then show them trying it. Keep any voiceover aligned with what the scene establishes.
- For a readable object such as an exam score or message, draw typography on a local canvas texture or an HTML overlay. Check the text, camera crop, focus and occlusion at the first relevant frame, mid-shot and the cut out. A fixed asset or pose that looks right in isolation may disappear behind a moving arm.
- If a large set renders slowly, profile a heavy shot. Batch static opaque scenery that shares materials and shadow settings. Keep moving props, character controls and transparent overlays separate so batching preserves the shot.
- Give quiet reactions an intended beginning and end. Use a change of gaze or breathing, then hold long enough to register. Export a representative exchange or reaction before committing to a long render.

## Dialogue, ambience and lip motion

For local Mandarin synthesis, Sherpa-ONNX can run Kokoro's multilingual model. Check the installed model package and its documented Chinese speaker IDs. Its files include the model, voice embeddings, token vocabulary, Chinese lexicon and dictionary, and normalization rules. Generate one WAV for each line. Use a supplied recording when the user requests a real performance. Keep a speaker's voice settings consistent across lines.

For the [`kokoro-multi-lang-v1_0` model package](https://k2-fsa.github.io/sherpa/onnx/tts/all/Chinese-English/kokoro-multi-lang-v1_0.html) used in this workflow, install `sherpa-onnx` and `soundfile` in a project environment and point this example at the extracted model directory. Check the metadata before reusing a speaker ID with a different model bundle.

```python
from pathlib import Path
import sherpa_onnx as so
import soundfile as sf

root = Path("kokoro-multi-lang-v1_0")
voice = so.OfflineTtsKokoroModelConfig(
    model=str(root / "model.onnx"),
    voices=str(root / "voices.bin"),
    tokens=str(root / "tokens.txt"),
    lexicon=",".join(str(root / f"lexicon-{lang}.txt") for lang in ("us-en", "zh")),
    data_dir=str(root / "espeak-ng-data"),
    dict_dir=str(root / "dict"),
    lang="zh",
)
tts = so.OfflineTts(so.OfflineTtsConfig(
    model=so.OfflineTtsModelConfig(kokoro=voice, num_threads=4),
    rule_fsts=",".join(str(root / f"{name}-zh.fst") for name in ("date", "number", "phone")),
))
line = tts.generate("我们先看看这道题。", sid=47, speed=0.96)
sf.write("dialogue.wav", line.samples, line.sample_rate)
```

Audition each voice against the character and keep the speaker, voice, mouth controls and captions linked by line. Trim excess leading silence in the first recording without clipping the initial consonant. Count both the timeline offset and any remaining silence. If the first word is late, move the line, lip motion, captions and reactions together. Lower music or effects that mask the first word.

Measure each final WAV before assigning subtitle durations and camera beats. Time the animation from the trimmed and adjusted audio, including any silence intended as part of the performance. For an initial mouth animation, compute an amplitude envelope from the final line at about 50 Hz, smooth it, and sample it at export time using the speaker and line offset. This drives mouth opening. Use phoneme timings and mouth shapes if the brief calls for precise articulation.

Mix dialogue, room ambience, foley and music at the same sample rate, preferably 48 kHz. Match paper and utensil sounds to the visible contact. Leave space around the important lines and check the rendered audio as well as the source mix.

## Verify the deliverable

```sh
ffprobe -v error -show_entries 'format=duration:stream=codec_name,width,height,avg_frame_rate,nb_frames,channels' -of json sample.mp4
ffmpeg -v error -xerror -i sample.mp4 -f null -
ffmpeg -hide_banner -i sample.mp4 -map 0:a:0 -af ebur128=peak=true -f null -
```

Run the last command for films with audio. Check dimensions, frame count, duration and audio streams against the plan. The starter sample is silent unless you supply audio.

Replay the final MP4 from zero. Check when the first meaningful word actually becomes audible. An early subtitle, breath, chime or music onset cannot establish this. For a timed check with a clean first-line recording, run [check_opening.py](../scripts/check_opening.py) with FFmpeg and NumPy in the audio environment. Pass the isolated line at its final speed and pitch. The script estimates its position in the first six seconds of the mix by waveform matching. Confirm by ear, especially for breaths, masked speech or an inconclusive match. If the opening misses the target, fix the timing and recheck unless the brief calls for the delay.

```sh
python3 "$HWSP_DIR/scripts/check_opening.py" sample.mp4 voice/first-line.wav
```

Set `HWSP_DIR` to the folder containing this skill's `SKILL.md`. Exit codes are 0 for an estimated onset within 0.3 s, 1 for a later match and 2 for an inconclusive check. Without an isolated line, check the dialogue track and listen against the picture directly.

Review the entire exported sequence with sound. Inspect close-ups and moving shots at delivery resolution for soft faces, warped collars or hands, clipping and broken glyphs. Check every speaker change, visible lip movement, pauses, transition and final beat. Verify that dialogue and narration captions match the audio and stay clear of faces, key props and the platform controls. When a defect recurs, correct the shared rig, camera, typography or speaker mapping and revisit every affected shot. If review was limited to samples or technical checks, state that scope.

For an educational story, cross-check the exported problem, clues, answers, formulas or examples against what viewers hear and can read.

## Douyin publishing copy

Keep publishing material out of dialogue, shots, end cards and runtime. When asked for a Douyin package, provide the requested fields together in copyable text. Lead the title with a recognizable dilemma or contrast from the final cut. In the Description, explain what happened, why the character got stuck and what they tried. Choose relevant Hashtags. For a pinned comment, offer a practical prompt or a question viewers can answer from experience. Respect limits on promotion and calls to action. After a recut, update any requested copy and its accompanying file to match the latest story.
