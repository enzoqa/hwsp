---
name: hwsp
description: Build editable 3D animated shorts and staged 3D scenes in a browser, then deliver a rendered video. Use when the user wants reusable characters, controllable camera and performance timing, or the Three.js/WebGL approach to making an animated film from a brief. 适用于用代码做可修改的 3D 动画短片、同一角色的多镜头表演，以及逐帧导出成片。
---

# HWSP — procedural 3D video

Use this workflow when the user explicitly requests HWSP, for example “用 hwsp 的 skill” or `$hwsp`.

Build the sets, characters, lighting and camera as browser-rendered 3D scenes. When the user asks for the HWSP look, use the style guidance in the production guide and match any reference they specify. Give the scene a time-based render function so specific poses, cuts and pauses can be revised and rendered again.

**Open on speech for voiced shorts.** Start the first meaningful line as close to frame one as practical. Aim for the first intelligible syllable within 0.3 s. Establish the situation visually while the character speaks. Check the opening with sound before rendering and in the final MP4. Respect explicit silent openings, fixed timing and silent films.

**Show the opening question over the action.** For Douyin stories, default to [one short question at the top of the frame](references/production.md#opening-question). Show it fully from frame one, hold it in place across cuts and fade it out by about 5–6 seconds. Keep the scene moving and dialogue captions below. Leave the question unvoiced. Honor requests for a clean frame and protect blind exercises from spoilers.

**Keep scripted dialogue intact.** When optimizing a prompt, preserve specified lines, speakers and order unless the user authorizes rewriting them. Tighten staging and redundant action first. For dialogue-led educational stories, let characters demonstrate the method through conversation and action. Respect bans on narration, added lines and closing summaries.

**Fit the form to the brief.** For open-ended Douyin shorts, default to [one self-contained sketch](references/production.md#douyin-sketches) at natural speed (usually 25–35 s). Let a conflict lead to a laugh and a reversal. For “一分钟左右”, plan one continuous story near a minute. Follow the requested genre and ending. For [emotional stories and learning exercises](references/production.md#emotional-stories-and-learning-exercises), preserve the reveal, reaction and practice time.

**Match the ending to the script.** When inviting viewers to respond, default to one sincere question spoken aloud by the character. For “最后画面同步出现” with a fixed final action, show the prompt over that action. Follow the [ending guidance](references/production.md#interactive-endings) and preview the last exchange with sound.

**When asked for Douyin covers**, use the [cover workflow](references/production.md#douyin-covers) on the latest cut. Default to landscape 4:3 and portrait 3:4 for the requested orientations. Check actual dimensions, safe margins and readability at thumbnail size. Keep covers separate from the film.

1. Read [the production guide](references/production.md) before scripting. Plan each shot's timing, framing, actions and dialogue. Honor specified shot lists, runtimes and pauses. Show why the character changes course and how they try the new approach. Cue entry to and return from imagined scenes. Time cuts and reactions to the recorded voices.
2. Reuse the same character geometry, costume materials and controls across shots. Preview the opening, a speaking close-up, the payoff and any key transition in motion at the delivery crop with sound. Check style, acting, voice assignment, hand-to-prop contact and readable objects before the full render.
3. Make the frame a function of absolute time. Load assets and fonts before the first frame. Drive animation from keyed values, seeded samples or an absolute-time timeline. Make shots independently seekable so a changed shot or frame range can be checked without playing the entire project.
4. Render at the requested resolution and aspect ratio. Choose the full-page capture route when subtitles or graphics are HTML overlays. For a single composited canvas, the starter also supports Chrome WebCodecs and FFmpeg muxing. Use HyperFrames as the project timeline and preview when the project uses it. The starter works as a standalone Three.js project.
5. For a finished film, decode the export and review the whole cut with sound. Verify speech onset, image clarity, captions, speaker sync and the last spoken line against the brief. Fix recurring defects throughout and recheck the export. Deliver the latest MP4 as a playable attachment or clickable file link. State any review gaps and material limitations, including approximate lip sync. For “我要发抖音”, provide the latest title, Description, Hashtags and pinned comment directly in chat.

Copy [the starter](assets/starter/) into a separate video project before editing it.
