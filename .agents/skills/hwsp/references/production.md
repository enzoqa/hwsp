# Browser-rendered 3D short

## Opening and pacing

- Start inside the action. Use the first frame to identify the situation through a prop, setting or short label. Let the first line surface a specific question, difficulty or surprising contrast. Skip greetings, opening logos, establishing silence and music-only lead-ins. Play any opening cue under the line.
- For a fast opening, play just the first two seconds. For example, a hand touches a still-dark phone, the door opens and Mom says “又在玩手机！” Sync the accusation, caption and interruption of the music to the action. Keep the dark screen visible so viewers can spot the misunderstanding. Can they tell what the character is doing and why to keep watching without reading the post? If the hook only works in the caption, move the necessary detail into the scene.
- When “一分钟左右” appears in a template but the detailed brief says “25–35 秒，一分钟是上限”, plan for 25–35 seconds. End as soon as the payoff lands. Measure the actual cut against the target and ceiling separately. If fixed lines need more time, preserve them and report the actual duration.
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

## One continuous story

Start with what a character wants and what makes it hard to act. Choose a concrete detail the camera can follow through the conflict. Use it to surprise the viewer, expose a feeling and show a different choice. A single gesture can do all three. Let the premise decide how much humor, tenderness or explanation it needs. Never require a joke, confession or lesson just to complete a pattern.

**Example · 消失的五支笔** (illustrative rewrite for an open brief)

> “小林的铅笔，报数！” 五支铅笔从五个同学的桌上弹起来，齐声答“到！” 小林刚要跟着笑，同桌又摊开了手。“最后一支也借我呗？” 他攥紧笔，瞄了眼同学们，还是慢慢松开了手。
>
> 晚上，妈妈看着空文具盒。小林低下头。“我怕不借，他们就不跟我玩了。” 妈妈把自己手里的笔递给他，又学着同桌的样子摊开手。“咱俩试试。借我支笔？” 小林刚要递过去，又缩了回来。“我这支还要用，你先把上次的还我吧。”
>
> 第二天，同桌又摊开了手。小林握着妈妈的笔，也摊开了另一只手。“昨天那支，先还我吧。” 同桌一愣，从笔袋里掏出一支铅笔。那支笔跳到小林手心，立正敬礼。“报告，归队！” 小林忍住笑，低头数了数，抬眼轻声问：“剩下那几支，换你怎么要回来？”

The roll call makes the missing pencils funny and shows how often the child has given in. The repeated open hand connects the pressure, the rehearsal and the real attempt. The returning pencil lets viewers see the result. Keep the joke on the situation and give the child room to speak. Use the example only as a craft reference. Respect locked dialogue and any specified outcome.

- For a short cut, combine the request and the child's hesitation in one shot. For a longer cut, let the other person respond and give the child time to try again. Remove repetition before sacrificing the reason for the choice. Fit any second example or callback inside the action without a separate teaching scene or recap.
- A quick push-in, comic lettering or a talking prop can draw attention to the key detail. Let the effect clear as the character reacts. A quiet glance may carry the same idea in a sensitive scene. Keep recurring characters recognizable across episodes and vary how each conflict plays out.
- Check the transition at normal speed. Does the viewer understand why this person hesitates, what they try and why the result matters? If a gag could be dropped into any story, connect it to the decision or cut it. If a tip sounds like a lecture, show someone trying it under the original pressure. If a callback would undercut a sincere ending, finish on the changed behavior or the unresolved feeling.
- For a surprise, plant a visible clue and check captions, translations and props for spoilers. Give the punchline and reaction room to register before the [closing question](#interactive-endings). Keep it in the same scene without a follow request or a second ending.

### Performance and continuity

Plan the key reaction as a change the viewer can follow. Let the eyes find the surprise, then open the brows and jaw, catch the moving hand and settle into a glance or a tiny recoil. Aim for about 1.3–2 seconds of readable close-up for a major shock, awkward pause or deadpan response (roughly 32–48 frames at 24 fps). Keep the shorter reactions quick. Ease out impact graphics early so the viewer can see the face. Watch at normal speed on a phone-sized preview. If the expression is only clear when paused, extend the performance locally. Keep speech and rhythmic actions at natural speed, shift downstream audio and captions together, and check the cut again.

- A small action can raise the opening question. A child erases a correct answer as footsteps approach. Show the correct answer, the approaching parent and the erasing in a readable sequence. Let viewers wonder why. When an opening depends on silence or a cue, preserve it and bring speech in as soon as the action allows.
- For a flashback, mark the rewind with a clear sound or picture change. Match framing at the return and replay only enough of the opening to orient the viewer. Check that one bell or door opening still reads as one event. For a later reversal, repeat the gesture and change the result, such as Mom returning with an apple.
- For a time jump, match the camera angle and track what changes. In the phone example, jump from 19:00 to 20:00 to 21:00 as the child fills pages and slumps. Keep the phone untouched and the door closed until the interruption. Check the order of cause, discovery and reaction, including what the character can see before speaking.
- Track the same prop and its changing state across shots. For example, the child reaches for the same eraser again, sees a badminton racket and lets go. Compare the two shots for continuity and make the change legible without narration. Keep the hand, object and reaction in view. Lower music around the decisive sound.
- Use a fading smile, a folded test paper or a pause in a familiar routine to show disappointment. Give both sides believable motives. Avoid caricaturing a parent, assigning one cause to every child's behavior or promising a future result. End on a small action that shows what changed. Preserve an unresolved feeling when the script calls for it. Skip the extra pep talk, exaggerated crying and invented success scene.
- For listening, pronunciation or reasoning challenges, mark exactly when the learner gets each clue. Keep the first blind listen free of transcript, translation and answer labels. Check subtitles, prop text, colors and any exported subtitle track for early clues. Show accurate bilingual captions when requested at the reveal. Use natural, distinct recordings, lower music during examples and replay the same sample where comparison depends on it. Never simulate difficulty with distortion. Check the actual sounds and the reveal order in the export.
- For homework stories, show both perspectives through specific actions. A parent glances at work messages, a child grips a pencil and watches the parent's expression. Show the adult changing a concrete behavior, then let the child try a fresh problem. Keep advice inside the exchange. Avoid diagnosing the child or presenting one family's experience as a universal cause.
- For a worked example, verify the starting groups, each move and the result against the visible drawing and speech. In 8 + 7, regroup exactly two of the seven with the eight, leaving five. In 9 + 6, move one of the six. Keep all 15 dots accounted for in each example. Use a precise graphic overlay if necessary. Check before, during and after the move for lost or duplicated marks and hands covering the evidence. Preserve intentional wrong guesses, timing the guessed number in the subtitles to when it is actually spoken.

## Interactive endings

- Plan a comment invitation while scripting each Douyin short, even when the story ends on a laugh. Let the audience see the payoff first. Ask about one concrete choice, a remembered moment or the exact words they would use. A viewer should be able to reply in a few words. Avoid generic “你怎么看？” or “评论区告诉我”, stacked questions, forced engagement and withholding an answer for comments.
- Use a supplied audience question once. When the ending and dialogue are flexible, let the character ask it aloud and include it in the dialogue list, captions and revised prompt. Keep the invitation in the film even when the post has a pinned comment.
- For “反转后马上结束”, put the question silently over the reveal if permitted. For example, as the apple comes into view, show “你爸妈也有这个感应器吗？” and cut with the reaction. If the specified cut leaves no reading time, keep the cut and carry the question into the pinned comment.
- Preserve locked lines. When extra speech is disallowed but overlays are permitted, or the brief says “最后画面同步出现”, show the question over the last action. Keep it clear of the punchline, reaction and subtitles. Fit reading time into the shot without a freeze or extra end card. Honor an exact ending, clean-frame request or explicit ban on interaction. Keep “仅用于发布” material out of the film.
- Carry the preceding emotion into the question. Let the character look up from their work, meet the camera and ask as if speaking to a nearby classmate. Use relaxed brows, a small breath and a soft finish. Avoid a sudden grin, louder delivery, exaggerated pitch lift or a long silent stare. For example, “自学申论，大家最希望有人帮你解决什么？” should sound curious and gentle. If the tone feels forceful, compare alternate takes in context. Lowering volume alone leaves the intonation unchanged.
- Use the spoken question as its own synchronized subtitle. Show supplied choices or reply cues near the question without duplicating the same text or reading every option aloud. Leave enough time to read all choices on a phone as the character continues a natural reaction. Keep music below the final words. End in the scene without a second prompt, a recap or a demand for engagement.
- Replay from the preceding exchange through the final frame at normal speed. Where the ending allows interaction, check that the exported film invites a specific reply and gives viewers time to understand it. Listen for an uncut final syllable and a natural change of addressee. With sound off, can viewers read the question and any choices without losing the face, action or work being discussed?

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
- Block each reach as anticipation, contact, weight transfer and release. Lead a turn with the eyes, follow with the head and shoulders, then settle the torso. Shift the center of mass over the planted foot or seat. Let the elbow and wrist follow a curved path and fingers close at contact. Keep the prop anchored until release. At normal speed, check both sides of the handoff for sliding feet, floating hands, sudden resets or identical motion on every syllable.
- Separate the boundary between shots from the movement within each shot. Keep changes in body position, props and wardrobe consistent across the cut unless the story jumps in time. Tune face and shoulder poses at the actual camera angle.
- When the story enters a character's thoughts, memory or imagination, tie the entry to a visible or audible cue in the current scene. A push toward the character with classroom ambience fading into the imagined space can establish the shift. Bring viewers back through a cue they already recognize, such as the test broadcast or the unfinished page. Review the two cuts in sequence with sound and check that the change of setting reads on first viewing. Time any English text or translation to the intended reveal.
- Show the cause of a character's decision in a preceding beat. For example, show the student exhausted after finishing homework before they choose a smaller review task, then show them trying it. Keep any voiceover aligned with what the scene establishes.
- For a readable object such as an exam score or message, draw typography on a local canvas texture or an HTML overlay. Check the text, camera crop, focus and occlusion at the first relevant frame, mid-shot and the cut out. A fixed asset or pose that looks right in isolation may disappear behind a moving arm.
- If a large set renders slowly, profile a heavy shot. Batch static opaque scenery that shares materials and shadow settings. Keep moving props, character controls and transparent overlays separate so batching preserves the shot.
- Give quiet reactions an intended beginning and end. Use a change of gaze or breathing, then hold long enough to register. Export a representative exchange or reaction before committing to a long render.

## Dialogue, ambience and lip motion

- Choose by character age, temperament and scene. Use supplied takes or the user's specified workflow. Default to local Qwen3-TTS for new dialogue. Keep speech local and report missing prerequisites without switching to a cloud provider. Handle music and effects separately.
- For a new fictional voice, use VoiceDesign to create a short reference. Save the selected WAV and its exact transcript. Use Base with that reference for each line by the same character. On Apple Silicon, check the existing MLX Audio environment and the project's model paths (including FILM_QWEN_MODELS) before downloading anything. Reuse existing references for returning roles.
- When available, use the local runner at `~/.config/hwsp/voices/speak` with `original-dialogue.txt takes` from the project directory. Read its adjacent `cast.json` and audition the relevant roles. It uses the installed 1.7B Base by default. For a lighter local run select `--model 0.6b`. For an explicitly requested local CosyVoice comparison use `--model cosy` in a separate takes directory and listen for words carried over from the reference. To audition only selected lines use a fresh output directory and `--only 01 02 --seed 47`. Pass a project-specific `--cast cast.json` for other role keys, with each role mapped to an `audio` path relative to the file and its exact `ref_text`. Select the final takes into `voice/` before timing. Release the speech model before rendering on memory-constrained machines.
- Check reusable voices and the project's casting notes first. A saved label is only a candidate. Compare plausible voices on the same everyday line and an emotional reply, then play the exchange with the other character. Listen without the picture for distinct speakers, natural Mandarin, age fit, breathing, stress, pronunciation and a believable change of emotion. Reject forced pitch shifts, announcer delivery and a borrowed voice that only fits a different role. If listening is unavailable, disclose the gap.
- Record the selected voice reference, speaking style and pronunciation notes per role in the project. Reuse them for returning characters. Keep one final isolated recording per line. Preview mouth, cheeks, brows and gaze together. Keep listeners responsive without driving their mouths from the speaker's track.

Link the speaker, voice, mouth controls and captions by line. Trim excess leading silence in the first recording without clipping the initial consonant. Count both the timeline offset and any remaining silence. If the first word is late, move the line, lip motion, captions and reactions together. Lower music or effects that mask the first word.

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

Before timing shots, run [check_takes.py](../scripts/check_takes.py) with Python 3 and FFmpeg against the original spoken lines and the selected recordings. Give repeated lines separate keys. Keep silent overlays out of this list.

```sh
python3 -B "$HWSP_DIR/scripts/check_takes.py" original-dialogue.txt voice
```

For older projects with `line0.wav`, `line1.wav` and so on, pass the folder containing those files and add `--zero-based`. The check lists all missing, undecodable, empty or nearly silent takes with speaker and text. Resolve each issue and rerun before timing. A subtitle, a moving mouth or an audio file containing noise cannot stand in for a spoken line.

Listen to each take against the script, including short replies. Check the speaker, missing or added syllables, names, numbers, contextual readings such as “第二行” (háng), tones and word endings. For local retakes, keep the approved text and role, generate just the affected keys into a fresh directory with a different seed and audition in context. Replace only the selected takes. If a line remains unavailable, identify it by key and speaker and keep the cut labeled as a draft.

For Mandarin dialogue on a Mac, run `python3 ~/.config/hwsp/voices/proofread.py original-dialogue.txt voice` when available. It uses the local Whisper CLI to flag transcript differences for listening. Read the flags even on a successful exit and listen to each flagged word. A matching transcript can miss tone errors and a mismatch can be a transcription error. Keep the approved script unchanged.

Check the actual mix before rendering and the final MP4 after export. Listen for missing words, extra syllables, incorrect tones and clipped endings. After a replacement, remeasure the recording, update captions, mouth motion and downstream cuts, rebuild the mix and verify the new export.

For projects using a dialogue list and timed recordings, run [check_dialogue.py](../scripts/check_dialogue.py) from the project directory with the same audio environment. Save the source list **before** adapting the prompt, including the final audience question if spoken. Update it only for user-approved changes. Comparing two files generated from the same rewrite can miss an unintended edit.

```sh
python3 -B "$HWSP_DIR/scripts/check_dialogue.py" mix.wav . original-dialogue.txt
python3 -B "$HWSP_DIR/scripts/check_dialogue.py" sample.mp4 . original-dialogue.txt
```

- The UTF-8 list contains one `key|role|text` per spoken line in performance order, e.g. `10|student|自学申论，大家最希望有人帮你解决什么？`.
- Save final isolated recordings as `voice/<key>.wav` and a `plan.json` with ordered `voices` (string `key` and `role`, numeric `start` and `length` in seconds) and dialogue-only `captions` (each with `text`). Keep IDs stable. After retiming a reaction, use the final playback timestamps. If comic lettering is drawn directly in the scene, keep a separate transcript of spoken lines for checking. Exclude visual effects and silent titles from dialogue.
- If all take IDs are absent, the checker uses script order and speaker roles. When `voice/` is absent, it checks the script's numbered WAVs in `raw/`. Confirm these are final recordings. It reports omitted Chinese commas at display breaks inside a line. Add `--strict-punctuation` to require them too. Other text differences need review.
- Check reported caption timing issues, weak waveform matches or audio shifts over 80 ms. The tool compares planned text and isolated recordings to the mix. Verify actual speech, tone, rendered text and lip sync by watching and listening. Missing references or incompatible timelines leave the automated check incomplete. Report the scope of any direct review.

### Review the final cut

Review the entire exported sequence with sound. Follow the opening detail through the character’s choices. Check that changes in tone make sense at normal speed and that any practical action is clear without the post. Inspect close-ups and moving shots at delivery resolution for soft faces, warped collars or hands, clipping and broken glyphs. Check every speaker change, visible lip movement, pauses, transition and final beat. Verify that dialogue and narration captions match the audio and stay clear of faces, key props and the platform controls. When a defect recurs, correct the shared rig, camera, typography or speaker mapping and revisit every affected shot. If review was limited to samples or technical checks, state that scope.

For an educational story, cross-check the exported problem, clues, answers, formulas or examples against what viewers hear and can read.

After checking the film, remove confirmed disposable render intermediates created for this project, such as regenerable frame sequences. Preserve master exports, reusable project files, source audio and artwork, environments, models and weights. Leave shared or uncertain files alone.

## Douyin covers

For “我要发抖音”, “封面” or “横竖两版”, include **landscape 4:3** (e.g. 1440×1080) and **portrait 3:4** (e.g. 1080×1440) as separate images next to the latest MP4. Reuse matching verified covers where available. Honor a specific orientation, ratio or copy-only request. Keep the video's own aspect ratio unchanged.

1. Inspect frames from the latest cut and any supplied cover. Choose one expressive moment, one essential prop and a short, high-contrast headline that raises the story's question without spoiling it. Preserve specified wording exactly. Match faces, wardrobe, lighting and the visual style across versions.
2. Compose each orientation independently. For a 16:9 source going to 4:3, pull back, extend the setting and reposition the headline and figures. Avoid stretching, side clipping or conspicuous filler bars. Aim to reserve the outer 10% on each edge for expendable background. Keep every headline glyph, required figure, hand and key prop inside the safe area. Leave clean space between type and faces.
3. Check the exported files with [check_covers.py](../scripts/check_covers.py). From the project directory, set `HWSP_DIR` to the skill folder and pass only the default orientations requested.

```sh
python3 "$HWSP_DIR/scripts/check_covers.py" --landscape 横版封面.png --portrait 竖版封面.png
```

4. The tool checks pixel dimensions and reports suggested margins. Inspect each image at full size and as a small feed thumbnail in the target ratio. Read the headline character by character, check any numbers on props and verify that the expression, headline and intended extent of each figure survive the preview. Recompose if any fail. Distinguish local checks from an actual platform preview.
5. Preserve prior covers. Use descriptive new filenames such as `片名-横版封面-4比3.png` and `片名-竖版封面-3比4.png`. Return a labeled link with the full local path for each. A cover-only revision leaves the film and its other assets untouched.

## Douyin publishing copy

Keep publishing material out of dialogue, shots, end cards and runtime. For “我要发抖音”, deliver links to the film and both covers with the four separately copyable fields below in the reply, even when providing a file. Check both images and all four fields against the latest cut. Honor narrower requests. Prepare materials without posting them.

Carry the same conflict into the cover, title and Description. Use a telling action or line to suggest the stakes while saving the surprise for the film. Let the title add context to the cover. Invite a specific memory or a response the viewer might try without asking them to take sides.

- **发布标题** — Lead with a recognizable dilemma or contrast from the latest cut.
- **Description** — Explain what happened, why the character got stuck and what they tried. Use the audience's own terms naturally.
- **Hashtags** — Choose tags specific to the audience, topic and difficulty.
- **置顶评论** — Continue the same conversation and preserve any option order. Offer a short example reply or a sentence viewers can finish. For the pencil story, try “我先来一句：‘借笔可以，先把上次那支还我呗。’ 换你会怎么开口？” Avoid asking for personal details or promising an outcome.

Respect limits on promotion and calls to action. After a recut, update requested copy and its accompanying file to match the latest story.

## Retention review

Use actual analytics when provided. Compare the same elapsed time after posting, such as the first 24 hours, against a few recent films of similar duration, topic and format on the same account. Keep metric definitions and denominators consistent. Record missing values as unknown. With no analytics, give a test plan and label the creative hypothesis.

| Signal | Inspect in the exported cut | One possible test |
| --- | --- | --- |
| Views, first 2 s exits and 5 s retention | First spoken word, visible stakes, competing text | Start the conflict one exchange earlier |
| Average watch time and completion | Align the largest drop with its shot, line and subtitle | Remove one repeated explanation |
| Replay and comments | Check whether viewers enjoyed or missed the reveal | Extend only the key reaction |
| Shares, saves and comments per view | Which line or detail did viewers mention or use? | Change the closing prompt to invite a concrete response |

Report the observed change against the comparison set, a timecoded hypothesis and one change to test in the next comparable cut. A higher completion rate on a shorter film can coincide with fewer seconds watched. Use both, avoid attributing reach to one edit and never guarantee traffic.
