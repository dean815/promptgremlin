---
family: kling
kind: tool
last_verified: 2026-12-11
sources: [user-guide, kling-4-guide]
---
## All models
- Confirm which model the clip runs on. Kling 4.0 is the newer model; bullets not marked VIDEO 3.0 are for it. Kling 4.0 Flash: 3 to 20 seconds, 720p, no start-and-last frames or multiple keyframes. (kling-4-guide#1.3 Kling 4.0 Flash, #FAQ; hand-written: model order)
- Settings go beside the prompt, not in it: entry point (Omni Reference, the default, or Keyframes, never both), Generation Mode 720p / 1080p / 4K, Duration 3 to 30 seconds (default 10), Aspect Ratio 21:9 / 16:9 / 1:1 / 9:16 / Auto (default). Audio and multi-shot are always on; for one take, ask for one continuous shot, no cuts. (kling-4-guide#2.1 Choose a Creation Mode, #3.1 Omni Reference, #FAQ)
- Describe concrete visuals (lighting, materials, composition), not abstract terms like "premium look". Open with one sentence on subject, scene, action and emotion; add only what changes the result. Limit: 8,000 tokens. (kling-4-guide#2.2 Write Effective Prompts, #FAQ)
- Say what should be seen; negatives can cause errors. Keep two when wanted: no subtitles, no background music (the model may add both). With an animation style, exclude photorealism. (kling-4-guide#2.2 Write Effective Prompts, #3.1 Omni Reference)
- Assets are numbered in upload order: `@Image1`, `@Video1`, `@Element1`. Give each a role and scope ("@Image1 defines the scene; preserve its lighting") and say what must not carry over. Up to 15 assets: 10 images, 5 videos (30 seconds combined), 7 elements, 3 voice profiles. (kling-4-guide#3.1 Omni Reference, #FAQ)
- Long prompts: [Asset Roles], [Overall Settings], [Sequence of Events] in time ranges ("0–X s: ..."), [Audio]. Editing: open with "Edit @Video1", say what changes, add "Keep everything else unchanged"; "Reference @Video1" is read as a new generation. (kling-4-guide#3.1 Omni Reference)
- Dialogue: write the line in its language inside quotation marks; for a voice give age, tone, speed and emotion. Subtitles: give font size, alignment, display duration and sync. (kling-4-guide#3.1 Omni Reference)
- Keyframes (images only, up to 10): "Use @Image1 as the first frame" or "... and @Image2 as the last frame", then what happens between; middle frames one line each: "X–Y sec | Keyframe 1: ...". (kling-4-guide#3.1 Omni Reference)
- VIDEO 3.0: Multi-Shot switch (off = single shot), Custom Multi-Shot (label "Shot 1", "Shot 2"), Native Audio or not, 720p/1080p, 3 to 15 seconds. A bound Element locks look and voice; don't describe a bound voice. (user-guide#1. Multi-Shot Narratives, #2. Image-to-Video & Element Reference, #5. 15-Second Long-Shot Generation, #Kling VIDEO 3.0 Model Pricing)
- VIDEO 3.0 dialogue: speaker, bracketed tone, quoted line. Chinese, English, Japanese, Korean, Spanish only; other languages are translated to English. (user-guide#3. Native Audio Output)
