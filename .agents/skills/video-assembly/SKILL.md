---
name: video-assembly
description: "Production worker. Use for animatics, edits, speech timing, mixing, finishing and stems."
---

# Video assembly

Follow the Producer’s cut decisions. For campaigns build from
`shotlist.json` through `scripts/assemble.sh`. Keep selected
takes, edits, speech and intended pauses aligned at the target dimensions
and frame rate. A custom effect can enter as `edit.source_clip`.

Build the current sequence from usable material as it arrives. Give the
Producer enough of the neighboring action and sound to judge each change.
Identify stand-ins and any missing coverage. Preserve useful partial takes.
Keep alternate cuts, their inputs and stems separate from accepted work.
An edit comparison grants no authority to alter locks or generate assets.

Check that planned bridges survive playback. A `bridge.sound_lead_s` note
describes intent. The assembler does not create the sound lead from it.
Prepare the cue in the actual audio and listen across the cut.

- **R3** — `make animatic` produces `animatic.mp4` from selected stills,
  voice and rough music for a zero-video-credit timing check.
- **R4B** — `make assemble` with `OUT` set to `media/exports/draft_cut.mp4`
  inside the campaign keeps the draft separate from the master. Set `STEMS`
  to a separate directory for each cut to avoid replacing accepted tracks.
- **R5** — deliver `master.mp4` and clean `stems/`. Keep intermediate
  graphics in `media/work/`. Composite overlays and endcards after LUT and
  grain to preserve brand colors. Verify the approved edit after replacements,
  including performance, sound cues and removal of temporary material.

Honor scene bridges at natural speed. Match effects to visible contact and
keep speech clear. Measure VO with `qa_media.py voice`. Return an overlong line’s
time budget for the Producer to rewrite before authorized rerecording.
Preserve natural speech speed. Draft and final renders must
pass [QA](../video-qa/SKILL.md) at −14 LUFS (±1 LU) and ≤ −1.0 dBTP.

- [Editing and sound](references/cinematic-editing.md) for dialogue, scene
  changes, ambience and phone delivery.
- [Assembly options](references/assembly-options.md) for alternate cuts,
  trims, still montages, frame grids, mix levels, grading and stems.
- [Motion graphics](../hybrid-motion-graphics/SKILL.md) for editable UI and overlays.
