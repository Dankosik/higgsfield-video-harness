---
name: video-qa
description: "Media QA. Use when preparing Dailies, inspecting playback, checking a batch or verifying a master."
---

# Video QA

Decide whether each candidate delivers the brief, locked continuity,
active taste and any `test_take_check`. Report observable defects. Creative
preference belongs to the Director.

## Evidence by stage

Give a [fresh reviewer](../../../docs/delegation.md#pre-dailies-visual-critic)
the brief, `taste-active.md` or source log, shotlist, relevant script,
storyboard, style and references. Inspect the actual images and play the
videos. Contact sheets alone miss stutters and transient defects.

| Material | Evidence |
| --- | --- |
| Lookbook and stills | Candidate images and labeled grid or strip |
| Voice | `qa_media.py voice` JSON against the speaking window |
| Clips and cuts | MP4 playback, `clip` or `render` JSON and 3×2 sheet. Include `batch` JSON for the set. |
| R3 animatic and R4B draft | [Blind Viewer Read](../video-narrative/SKILL.md#blind-viewer-read) |
| R5 or upscale | Also inspect unscaled 1:1 crops for every clip and master. Require `batch --strict` before assembly. |

Use `render --verify-slices-dir` for masters over 20 seconds. Review all
segments of up to 20 seconds. Avoid loading raw masters above 25 MB.
[Probe examples](references/probes.md) cover flags, telemetry and logging.

## Verdict

Return a [Review Result](../../../docs/delegation.md#review-result) with
the evidence inspected, defect locations, impact and repair owner.

- `REVIEW_HANDOFF_INVALID` for missing or inaccessible required proof.
- `FAIL` for technical faults, visible drift, broken continuity, conflicting
  speech or captions, stray type or logos, a taste regression or a failed
  story beat. Check motion, lip sync, locked lighting and cross-cut changes.
  Reject subtitle walls, static holds over 8 seconds that cause fatigue, and
  unapproved speed changes or decorative transitions.
- `CONCERNS` for borderline findings. A metric alone may need visual confirmation.
- `PASS` only with complete evidence and no unresolved issues. Check product
  and place, offer, lettering, readability, safe framing and continuity at
  phone size.

For a warning, visual defect or borderline result, the [diagnostic table](references/defects.md)
maps signals and thresholds to verdicts, defect classes and possible fixes.
