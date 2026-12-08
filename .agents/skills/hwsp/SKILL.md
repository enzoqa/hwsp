---
name: hwsp
description: Build editable 3D animated shorts and staged 3D scenes in a browser, then deliver a rendered video. Use when the user wants reusable characters, controllable camera and performance timing, or the Three.js/WebGL approach to making an animated film from a brief. 适用于用代码做可修改的 3D 动画短片、同一角色的多镜头表演，以及逐帧导出成片。
---

# HWSP — procedural 3D video

Use this workflow when the user explicitly requests HWSP, for example “用 hwsp 的 skill” or `$hwsp`.

Build the sets, characters, lighting and camera as browser-rendered 3D scenes. Give the scene a time-based render function so specific poses, cuts and pauses can be revised and rendered again. A request for a finished video calls for an actual video file.

1. Translate the brief into a shot list with time ranges, framing, visible actions and dialogue. For dialogue-heavy scenes, establish the voice timing before animating reactions and setting cuts. Reserve the requested quiet beats in the timeline.
2. Reuse the same character geometry, costume materials and controls across shots. Animate gaze, head angle, blink, pose and props as needed for the performance. Place the camera and light for what the viewer has to read in each shot. Inspect faces, hand-to-prop contact and key objects at the actual output crop.
3. Make the frame a function of absolute time. Load assets and fonts before the first frame. Drive animation from keyed values, seeded samples or an absolute-time timeline. Make shots independently seekable so a changed shot or frame range can be checked without playing the entire project.
4. Render at the requested resolution and aspect ratio. Choose the full-page capture route when subtitles or graphics are HTML overlays. For a single composited canvas, the starter also supports Chrome WebCodecs and FFmpeg muxing. Use HyperFrames as the project timeline and preview when the project uses it. The starter works as a standalone Three.js project.
5. Decode and inspect the exported file. Verify dimensions, frame count, runtime and expected audio streams. Sample shots at their cuts and relevant moments within them. Check that readable objects, captions, reactions and pauses make it into the export. Report limitations that matter for the brief, including simplified facial animation or approximate lip sync.

Read [the production guide](references/production.md) for the scene contract, the runnable starter, Mandarin dialogue, and export verification. Copy [the starter](assets/starter/) into a separate video project before editing it.
