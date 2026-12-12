---
name: video-v2v-rewrite
description: "Production worker. Use for live-action changes to framing, lighting, sets, wardrobe or props that preserve a performance."
---

# Live-action rewrite

For `v2v_one_take` the supplied take replaces from-scratch casting and
stills in R2–R3. For `v2v_rescue_or_recam` apply the change only to the
assigned shots. The source governs speech, gaze, gesture and timing.
Output time must match source time, including through recuts and angle
changes.

Specify what may change and what each reference contributes. Keep all
other details stable. Respect the live duration and input limits for the
chosen tool. Preserve original audio sync and unedited areas across
chunk boundaries.

Verify the performance with playback and `qa_media.py clip`. Compare
untouched windows with `qa_media.py pixel-diff`. Follow the
[review requirements](../video-qa/SKILL.md).

[Tool limits and prompt examples](references/take-edits.md) cover Genjutsu,
Editing Room, camera changes, selective swaps and grading.
