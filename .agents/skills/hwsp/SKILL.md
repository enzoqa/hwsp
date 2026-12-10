---
name: hwsp
description: Build editable 3D animated shorts and staged 3D scenes in a browser, then deliver a rendered video. Use when the user wants reusable characters, controllable camera and performance timing, or the Three.js/WebGL approach to making an animated film from a brief. 适用于用代码做可修改的 3D 动画短片、同一角色的多镜头表演，以及逐帧导出成片。
---

# HWSP — procedural 3D video

Use this workflow when the user explicitly requests HWSP, for example “用 hwsp 的 skill” or `$hwsp`.

Build the sets, characters, lighting and camera as browser-rendered 3D scenes. When the user asks for the HWSP look, use the style guidance in the production guide and match any reference they specify. Give the scene a time-based render function so specific poses, cuts and pauses can be revised and rendered again.

1. Translate the brief into a shot list with time ranges, framing, visible actions and dialogue. When a character changes course, show what leads to the decision. For imagined scenes, plan how viewers will recognize the entry and return. For dialogue-heavy scenes, establish the voice timing before animating reactions and setting cuts. Reserve the requested quiet beats in the timeline.
2. Reuse the same character geometry, costume materials and controls across shots. Before committing to the full render, inspect a representative character shot and any key transition in motion at the delivery crop. Check the style, acting, hand-to-prop contact and readable objects.
3. Make the frame a function of absolute time. Load assets and fonts before the first frame. Drive animation from keyed values, seeded samples or an absolute-time timeline. Make shots independently seekable so a changed shot or frame range can be checked without playing the entire project.
4. Render at the requested resolution and aspect ratio. Choose the full-page capture route when subtitles or graphics are HTML overlays. For a single composited canvas, the starter also supports Chrome WebCodecs and FFmpeg muxing. Use HyperFrames as the project timeline and preview when the project uses it. The starter works as a standalone Three.js project.
5. Decode and inspect the exported file. Verify dimensions, frame count, runtime and expected audio streams. Check key shots with sound, including transitions, readable objects, captions, reactions and pauses. When asked for a finished film, deliver the verified MP4 as a playable attachment or clickable file link. Label the latest version and report any material limitations, including approximate lip sync where applicable.

Read [the production guide](references/production.md) for the scene contract, the runnable starter, Mandarin dialogue, and export verification. Copy [the starter](assets/starter/) into a separate video project before editing it.
