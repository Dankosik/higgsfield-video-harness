---
name: video-qa
description: "Worker and independent reviewer. Use for media QA, playback, batch and master verification."
---

# Video QA

Judge the exact candidate against the brief, locked continuity, active
taste and any `test_take_check`. For a test, say what the material can
establish and what remains open. A timing proof with temporary voices
cannot establish the final performance. Creative preference belongs to
the Director.

## Evidence by stage

The worker prepares evidence for a [fresh reviewer](../../../docs/delegation.md#pre-dailies-visual-critic).
The reviewer inspects the images and listens to the audio. For video,
personally watch moving playback with synchronized sound where present.
Frame grids, separate audio, silent decoding and player exit codes cannot
establish this. State whether you experienced playback in the verdict.

Every campaign review requires the brief, active taste or source log,
shotlist and applicable script, storyboard, style and references. For
blind reads record the first impression before opening creative sources.
Apply the same evidence requirements to early tests and recuts of the
same kind, including playback for animatics. Check planned transitions
against what can actually be seen and heard on both sides of the cut.

| Material | Evidence |
| --- | --- |
| Lookbook and stills | Candidate images and labeled grid or strip |
| Voice | `qa_media.py voice` JSON against the speaking window |
| Clips and cuts | MP4 playback, `clip` or `render` JSON and 3×2 sheet. Include `batch` JSON for the set. |
| R3 animatic, R4B draft and tests of meaning in a sequence | [Blind Viewer Read](../video-narrative/SKILL.md#blind-viewer-read) |
| R5 or upscale | Also inspect unscaled 1:1 crops for every clip and master. Require `batch --strict` before assembly. |

Use `render --verify-slices-dir` for masters over 20 seconds. Review all
segments of up to 20 seconds. Avoid loading raw masters above 25 MB.
[Probe examples](references/probes.md) cover flags, telemetry and logging.

## Verdict

Only the reviewer issues the [verdict](../../../docs/delegation.md#review-result).
The worker records it with the proof and handles technical repairs.

- `REVIEW_HANDOFF_INVALID` for missing or inaccessible required proof,
  including unavailable playback. A technical test alone cannot pass R5.
- `FAIL` for technical faults, visible drift, broken continuity, conflicting
  speech or captions, stray type or logos, a taste regression or a failed
  story beat. Check motion, lip sync, locked lighting and cross-cut changes.
  Reject subtitle walls, static holds over 8 seconds that cause fatigue, and
  unapproved speed changes or decorative transitions.
- `CONCERNS` for borderline findings. A metric alone may need visual confirmation.
- `PASS` only with complete evidence and no unresolved issues for the
  declared scope. Check product, place, offer, lettering, safe framing
  and readability in the intended placements.

For a warning, visual defect or borderline result, the [diagnostic table](references/defects.md)
maps signals and thresholds to verdicts, defect classes and possible fixes.
