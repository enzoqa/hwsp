# Browser-rendered 3D short

## Opening and pacing

- Start inside the action. Use the first frame to identify the situation through a prop, setting or short label. Let the first line surface a specific question, difficulty or surprising contrast. Skip greetings, opening logos, establishing silence and music-only lead-ins. Play any opening cue under the line.
- Check the first three seconds from a new viewer's perspective. Can they tell what the character is doing and why to keep watching without reading the post? If the hook only works in the caption, move the necessary detail into the scene.
- For Mandarin Douyin shorts, default to synchronized Simplified Chinese captions for all speech, subject to planned listening exercises below. At 1080×1920, start with 56–64 px bold white type with a dark outline, up to two lines. Break at natural phrases and leave the right and bottom interaction areas clear.
- Treat a new title and brief as a new film unless the user identifies a prior cut to revise. When asked to optimize the prompt and make the film, deliver both. Keep the revised prompt consistent with the actual shots, lines and timing.
- Before optimizing, separate the user's spoken lines from prop text, screen prompts, choices and publishing copy. Save the required lines in order with their speakers. Check against this source throughout production. For a fixed script, save time by staging action during speech and removing duplicate setup. For a flexible script, trim repeated explanations first. Preserve the cause of the decision, a concrete attempt and the result. Time a natural read-through including reactions and reading time. Let approximate timing flex to fit the performance. Keep listening, thinking and practice time intact for exercises. If hard limits conflict with locked dialogue, flag the conflict before changing words or speed.

## Opening question

- Write a question the intended viewer recognizes from experience. Pair it with the visible action so it adds a reason to keep watching. For example, as the mother asks “八加七等于多少？”, show “为什么你越着急，孩子越算不出来？” above the exercise. Save the child's explanation and correct answer for the scene. Avoid repeating the first line, announcing the outcome or copying the publishing title.
- Keep the question separate from the dialogue list, TTS, subtitles and posting copy. Use one or two short lines, bold white type with a dark outline and a yellow phrase or second line for emphasis. Leave room for interface controls. Move competing time or location labels. Keep the middle clear for faces, hands and the task, and the lower caption area clear for speech.
- Use absolute film time. Start fully visible at zero, keep the same words and position through camera changes, then fade once over the last few tenths of a second. Adjust to reading time and the reveal. Never delay the first action or speech, insert a title card, restart at a cut or extend the film. If the brief specifies an opening overlay, use it once. For blind listening or a puzzle, use a neutral question or omit it if it would give away the answer.
- Check the opening muted at phone size, then with sound. Inspect frame zero, every cut under the question, the fade and the first clean frame in the exported MP4. Confirm legibility, unobstructed acting and uninterrupted first-line audio. For a title-only revision, preserve the original file, audio, duration and remaining edit. Update the accompanying prompt with the actual words and timing.

For a composited 2D canvas, copy [opening-question.mjs](../assets/starter/opening-question.mjs) with the starter. Call it after drawing each fresh scene frame, including on seeks. The example begins fading at 5.35 s and clears at 5.75 s. For DOM overlays use the same timing and full-page capture.

```js
import { drawOpeningQuestion } from './opening-question.mjs';

// Inside renderAt(t), using the final canvas context and film time in seconds.
drawOpeningQuestion(ctx, t, ['为什么你越着急，', '孩子越算不出来？']);
```

## Douyin sketches

For an open brief, plan one conflict a newcomer can follow and one surprise that resolves it. In a series, reuse the characters’ motives, mannerisms and relationship. Make each episode understandable on its own. Vary who wins and how. For a learning topic, choose one accurate expression or idea that changes what a character does. Let the consequence explain it.

Work backward from the reveal. What does the viewer expect, which earlier detail makes the surprise believable, and what can the camera show without giving it away? Use this timing as a starting point. Several beats can play in a single shot.

| Time | Story and performance | Example · 食堂里的英语赌约 |
| --- | --- | --- |
| 0–3 s | Put the stakes in the first line and frame. | 两人在食堂排队，餐盘放在滑轨上。男生说“谁先说中文，谁请客！” |
| 3–8 s | Start the contest. Plant a clue in the action. | 女生说“Deal!” 男生一看到香菜盆就皱眉，把餐盘挪远了。女生瞥了一眼窗口。 |
| 8–15 s | Give the first laugh and change who seems ahead. | 男生拿起水果架上的苹果问“What's ‘apple’ in Chinese?” 女生说“Nice try.” 男生默默把苹果放回去。 |
| 15–23 s | Force a choice that exposes a weakness. | 女生说“Two lunches, please.” 阿姨舀起一大勺香菜。男生脱口而出“我不吃香菜！” |
| 23–28 s | Settle the opening question visibly. | 女生指指收款码。男生掏手机，阿姨把香菜原样倒回去。 |
| 28–30 s | Land a short second surprise if earned. Cut on the reaction. | 女生说“谢谢妈。”男生猛抬头，手机停在半空。切出。 |

- Give each exchange a new consequence, clue or change of expression. If the middle stalls, remove the repeated setup or combine it with an action. Keep a natural pause for the audience to notice the mistake. Avoid speeding up speech or adding empty cuts to meet a time mark.
- Preview at phone size with sound. At three seconds, can a new viewer say what is at stake? Midway, what outcome would they predict? At the end, can they see what changed and why? Check the reveal frame by frame for spoilers in captions, translations and props. Keep the final syllable and reaction readable. If the first reversal already lands, end there.
- By default, omit the teacher recap, follow request and audience question after the joke. Keep any requested closing lines or interaction. For a longer continuous story, preserve its arc and use smaller turns where the action slows.
- When the user provides retention data, match drop-offs to the actual dialogue and frames. Test one change at a time across comparable cuts and compare completion and replay where available. Treat the timing as a creative target, never a performance guarantee.

## Emotional stories and learning exercises

- For a quiet family or campus story, open on the action that raises a question. A child erases a correct answer as footsteps approach. Show the correct answer, the approaching parent and the erasing in a readable sequence. Let viewers wonder why. When an opening depends on silence or a cue, preserve it and bring speech in as soon as the action allows.
- Track the same prop and its changing state across shots. For example, the child reaches for the same eraser again, sees a badminton racket and lets go. Compare the two shots for continuity and make the change legible without narration. Keep the hand, object and reaction in view. Lower music around the decisive sound.
- Use a fading smile, a folded test paper or a pause in a familiar routine to show disappointment. Give both sides believable motives. Avoid caricaturing a parent, assigning one cause to every child's behavior or promising a future result. End on a small action that shows what changed. Preserve an unresolved feeling when the script calls for it. Skip the extra pep talk, exaggerated crying and invented success scene.
- For listening, pronunciation or reasoning challenges, mark exactly when the learner gets each clue. Keep the first blind listen free of transcript, translation and answer labels. Check subtitles, prop text, colors and any exported subtitle track for early clues. Show accurate bilingual captions when requested at the reveal. Use natural, distinct recordings, lower music during examples and replay the same sample where comparison depends on it. Never simulate difficulty with distortion. Check the actual sounds and the reveal order in the export.
- For homework stories, show both perspectives through specific actions. A parent glances at work messages, a child grips a pencil and watches the parent's expression. Show the adult changing a concrete behavior, then let the child try a fresh problem. Keep advice inside the exchange. Avoid diagnosing the child or presenting one family's experience as a universal cause.
- For a worked example, verify the starting groups, each move and the result against the visible drawing and speech. In 8 + 7, regroup exactly two of the seven with the eight, leaving five. In 9 + 6, move one of the six. Keep all 15 dots accounted for in each example. Use a precise graphic overlay if necessary. Check before, during and after the move for lost or duplicated marks and hands covering the evidence. Preserve intentional wrong guesses, timing the guessed number in the subtitles to when it is actually spoken.

## Interactive endings

- Resolve the current problem on screen before inviting discussion. Let the last action lead to a question about a specific difficulty the viewer might share. Keep a scripted noninteractive ending intact.
- Use an existing audience-directed line once. If the brief calls for a character to ask viewers, a private reflection or a silent look at the lens leaves that question unspoken. When wording is flexible, let the character voice the question. Keep any newly authorized line in the dialogue list, captions and revised prompt.
- For a question specified as simultaneous text over a final action, keep the scripted last line and overlay the question while the action continues. Leave enough reading time within the shot. Avoid an extra spoken line, freeze, separate end card or longer tail. Keep prompts labeled “仅用于发布” entirely outside the film. Follow any later request to speak the question.
- Carry the preceding emotion into the question. Let the character look up from their work, meet the camera and ask as if speaking to a nearby classmate. Use relaxed brows, a small breath and a soft finish. Avoid a sudden grin, louder delivery, exaggerated pitch lift or a long silent stare. For example, “自学申论，大家最希望有人帮你解决什么？” should sound curious and gentle. If the tone feels forceful, compare alternate takes in context. Lowering volume alone leaves the intonation unchanged.
- Use the spoken question as its own synchronized subtitle. Show supplied choices or reply cues near the question without duplicating the same text or reading every option aloud. Leave enough time to read all choices on a phone as the character continues a natural reaction. Keep music below the final words. End in the scene without a second prompt, a recap or a demand for engagement.
- Replay from the preceding exchange through the final frame. For a spoken question, listen with the screen hidden for a complete sentence and a natural change of addressee. With sound off, can the viewer read the prompt and any choices without losing the face, action or work being discussed?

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

For Douyin stories, use original instrumental music that follows the scene's emotional changes and synchronized everyday sounds. Keep the final line in the same acoustic space as the preceding dialogue.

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

### Check scripted lines

For projects using a dialogue list and timed recordings, run [check_dialogue.py](../scripts/check_dialogue.py) from the project directory with the same audio environment. Save the source list **before** adapting the prompt, including the final audience question if spoken. Update it only for user-approved changes. Comparing two files generated from the same rewrite can miss an unintended edit.

```sh
python3 -B "$HWSP_DIR/scripts/check_dialogue.py" sample.mp4 . original-dialogue.txt
```

- The UTF-8 list contains one `key|role|text` per spoken line in performance order, e.g. `10|student|自学申论，大家最希望有人帮你解决什么？`.
- The project contains final isolated recordings in `voice/<key>.wav` and a `plan.json` with ordered `voices` (string `key`, `role`, `start` and `length` in seconds) and dialogue-only `captions` (each with `text`). Keep line IDs stable across revisions.
- The check compares speakers and planned caption text to the list, then matches each recording and its tail against the export. Investigate a weak match or timing shift over 80 ms. It cannot judge the actual words inside a recording, vocal tone, visible mouth motion or rendered text. Verify these against the source by watching and listening. For other project layouts use the same checks directly.

### Review the final cut

Review the entire exported sequence with sound. Inspect close-ups and moving shots at delivery resolution for soft faces, warped collars or hands, clipping and broken glyphs. Check every speaker change, visible lip movement, pauses, transition and final beat. Verify that dialogue and narration captions match the audio and stay clear of faces, key props and the platform controls. When a defect recurs, correct the shared rig, camera, typography or speaker mapping and revisit every affected shot. If review was limited to samples or technical checks, state that scope.

For an educational story, cross-check the exported problem, clues, answers, formulas or examples against what viewers hear and can read.

After checking the film, remove confirmed disposable render intermediates created for this project, such as regenerable frame sequences. Preserve master exports, reusable project files, source audio and artwork, environments, models and weights. Leave shared or uncertain files alone.

## Douyin covers

When requested, deliver the specified orientations as separate images next to the final MP4. For “横竖两版”, compose **landscape 4:3** (e.g. 1440×1080) and **portrait 3:4** (e.g. 1080×1440). These are working defaults based on the user's previews. Honor any different requested ratio. Keep the video's own aspect ratio unchanged.

1. Inspect frames from the latest cut and any supplied cover. Choose one expressive moment, one essential prop and a short, high-contrast headline that raises the story's question without spoiling it. Preserve specified wording exactly. Match faces, wardrobe, lighting and the visual style across versions.
2. Compose each orientation independently. For a 16:9 source going to 4:3, pull back, extend the setting and reposition the headline and figures. Avoid stretching, side clipping or conspicuous filler bars. Aim to reserve the outer 10% on each edge for expendable background. Keep every headline glyph, required figure, hand and key prop inside the safe area. Leave clean space between type and faces.
3. Check the exported files with [check_covers.py](../scripts/check_covers.py). From the project directory, set `HWSP_DIR` to the skill folder and pass only the default orientations requested.

```sh
python3 "$HWSP_DIR/scripts/check_covers.py" --landscape 横版封面.png --portrait 竖版封面.png
```

4. The tool checks pixel dimensions and reports suggested margins. Inspect each image at full size and as a small feed thumbnail in the target ratio. Read the headline character by character, check any numbers on props and verify that the expression, headline and intended extent of each figure survive the preview. Recompose if any fail. Distinguish local checks from an actual platform preview.
5. Preserve prior covers. Use descriptive new filenames such as `片名-横版封面-4比3.png` and `片名-竖版封面-3比4.png`. Return a labeled link with the full local path for each. A cover-only revision leaves the film and its other assets untouched.

## Douyin publishing copy

Keep publishing material out of dialogue, shots, end cards and runtime. For “我要发抖音”, put four separately copyable fields in the reply, even when providing a file. Honor narrower requests. Prepare copy only unless the user explicitly requests publishing.

For sketches, tease the stakes in the title and Description without revealing the punchline. For emotional stories, anchor the copy in a telling action or line. Let the title add context to the cover. Invite a specific memory in the pinned comment without asking viewers to take sides.

- **发布标题** — Lead with a recognizable dilemma or contrast from the latest cut.
- **Description** — Explain what happened, why the character got stuck and what they tried. Use the audience's own terms naturally.
- **Hashtags** — Choose tags specific to the audience, topic and difficulty.
- **置顶评论** — Follow the film's actual question and option order when present. Invite a concrete experience or difficulty without requiring personal information, withholding the solution or promising an outcome.

Respect limits on promotion and calls to action. After a recut, update requested copy and its accompanying file to match the latest story.
