---
name: hwsp
description: Build editable 3D animated shorts and staged 3D scenes in a browser, then deliver a rendered video. Use when the user wants reusable characters, controllable camera and performance timing, or the Three.js/WebGL approach to making an animated film from a brief. 适用于用代码做可修改的 3D 动画短片、同一角色的多镜头表演，以及逐帧导出成片。
---

# HWSP — procedural 3D video

Use this workflow when the user explicitly requests HWSP, for example “用 hwsp 的 skill” or `$hwsp`.

Build the sets, characters, lighting and camera as browser-rendered 3D scenes. When the user asks for the HWSP look, use the style guidance in the production guide and match any reference they specify. Give the scene a time-based render function so specific poses, cuts and pauses can be revised and rendered again.

**Open on speech for voiced shorts.** Start the first meaningful line as close to frame one as practical. Aim for the first intelligible syllable within 0.3 s. For a fast Douyin opening, make the conflict clear within two seconds through the action and the line together. Check the opening with sound before rendering and in the final MP4. Respect explicit silent openings, fixed timing and silent films.

**Show a hook over the action.** For Douyin stories, default to [one short question at the top of the frame](references/production.md#opening-question). Show it from frame one across cuts and fade it out by about 5–6 seconds. A surprising statement can work too. Clear it before it competes with a visual joke or an important expression. Leave the hook unvoiced. Keep dialogue captions below, honor requests for a clean frame and protect blind exercises from spoilers.

**Keep scripted dialogue intact.** When optimizing a prompt, preserve specified lines, speakers and order unless the user authorizes rewriting them. Tighten staging and redundant action first. For dialogue-led educational stories, let characters demonstrate the method through conversation and action. Respect bans on narration, added lines and closing summaries.

**Build [one continuous story](references/production.md#one-continuous-story).** Let humor, empathy and practical value grow out of the same conflict. An unexpected action can get a laugh and reveal what a character fears. Let that fear motivate a useful choice. Show the consequence and, where it fits, bring back the opening detail with a new meaning. Blend these elements within scenes. Give each as much space as the brief supports, without quotas, separate segments or a genre selection step.

Follow the requested script, tone and runtime. For an open, fast-paced Douyin short, aim for 25–35 seconds at natural speed. Treat “一分钟左右” as an approximate target and “一分钟以内” as a ceiling. A specific pacing or ending instruction takes priority over a generic duration in the prompt. Trim repeated setup before shortening a key reaction, a revealing silence or a chance to try the method.

**Invite comments by default in every Douyin story.** Plan [one easy-to-answer question](references/production.md#interactive-endings) that grows from the final choice or reaction, including after a comic twist. Let the character ask it naturally with synchronized captions. For locked dialogue, “最后画面同步出现” or “笑点一到就结束”, put it silently over the final action when permitted. Cut on the payoff without adding a spoken outro. Honor a fully specified or explicitly noninteractive ending. Keep the pinned comment on the same topic.

**“我要发抖音” means a complete publishing package.** Use the latest cut. Deliver [both covers](references/production.md#douyin-covers) (4:3 landscape and 3:4 portrait), links to the film and covers, plus [four copyable fields in chat](references/production.md#douyin-publishing-copy). Honor narrower requests such as “只要文案” or “只做竖版”. Keep assets separate from the film. Publishing itself requires an explicit request.

1. Read [the production guide](references/production.md) before scripting. Plan each shot's timing, framing, actions and dialogue. Honor specified shot lists, runtimes and pauses. Follow the same conflict through the character’s reaction, decision and next action. Cue entry to and return from imagined scenes. Time cuts and reactions to the recorded voices.
2. Default to local Qwen3-TTS 1.7B for new dialogue. Honor supplied recordings or a requested alternative. [Audition the cast](references/production.md#dialogue-ambience-and-lip-motion) in a short exchange. Before timing shots, [check every take](references/production.md#check-scripted-lines) against the approved script and listen for pronunciation. Replace missing or faulty lines first. Check the mix before rendering. Reuse character geometry, costume materials and controls. Preview the opening, speaking close-up, reaction and payoff together at phone size with sound. Check acting, hand-to-prop contact and readable objects before the full render.
3. Make the frame a function of absolute time. Load assets and fonts before the first frame. Drive animation from keyed values, seeded samples or an absolute-time timeline. Make shots independently seekable so a changed shot or frame range can be checked without playing the entire project.
4. Render at the requested resolution and aspect ratio. Choose the full-page capture route when subtitles or graphics are HTML overlays. For a single composited canvas, the starter also supports Chrome WebCodecs and FFmpeg muxing. Use HyperFrames as the project timeline and preview when the project uses it. The starter works as a standalone Three.js project.
5. Decode and review the whole cut with sound. Check opening speech, image clarity, reaction timing, [dialogue and captions](references/production.md#check-scripted-lines) and the closing invitation against the brief. Fix recurring defects throughout and recheck. Deliver the latest MP4 as an attachment or file link. State review gaps and material limitations, including approximate lip sync. When performance data is available, [review retention](references/production.md#retention-review) before recommending a recut.

Copy [the starter](assets/starter/) into a separate video project before editing it.
