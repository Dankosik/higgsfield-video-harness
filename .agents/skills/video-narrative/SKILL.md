---
name: video-narrative
description: "Story and pacing. Use when developing treatments, connecting scenes, cutting filler or checking a cold viewer’s read."
---

# Video narrative

Find what holds attention and what stays with the viewer. Test a treatment
by imagining the opening, the decisive moment and the ending together.
A different point of view, a sound withheld or a change in distance can
make the same event mean something else.

## Narrative Lock

The Producer records the agreed intent in the script and storyboard. The
worker carries it into `shotlist.json` (`narrative_lock`). Keep these fields
specific to the film and revisit them with the Director if the intent changes.

- **Human truth** — the recognizable friction, desire or physical reality.
- **State shift** — how feeling or understanding develops.
- **POV and voice** — who experiences it and what would break the tone.
- **Causal spine** — what holds the sequence together. In drama look for
  cause and consequence. In a music video it might be a movement that
  returns transformed when the chorus hits.
- **2 + 2** — what the viewer can infer and what may remain open.
- **Primary misread risk** — what must be clear, by when and from which cue.

Give every shot a narrative job (`beat_function` and viewer `delta`).
Compare the cut without a doubtful shot. Place, cause, reaction, rhythm
and breathing room all count. In multi-scene work, declare `scene` on
each shot and a `bridge` at every change. Preserve natural speed. Kinetic
pacing requires an actual Director request cited in `pacing_approved_by`.
See [shot roles](../../../docs/ad-craft-glossary.md) for the vocabulary.

## Blind Viewer Read

For the R3 animatic, R4B draft and any sequence testing meaning, a fresh
reviewer first experiences the cut under the audience's viewing conditions.
For silent autoplay start muted. For a music video start with sound. Always
watch with synchronized sound where present. Check each promised placement.

Before opening the creative sources or annotated strip, record what you
noticed, felt and inferred, where that changed and any confusion. Then
compare with the agreed intent at the relevant moment. Flag a triggered
misread, missing connection, filler or break of voice as `NARRATIVE_DEFECT`.
Respect a deliberate delay or open ending. Report where the evidence runs
out. One review cannot establish audience preference.

- [Story patterns](references/narrative-structures.md) by protagonist and runtime.
- [Scene bridges](references/scene-bridges.md) for coverage, pacing and manifest fields.
- [Diagnostics](references/narrative-diagnostics.md) for ambiguous objects, weak turns or a failed cold read.
