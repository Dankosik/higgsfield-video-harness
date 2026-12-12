---
name: video-narrative
description: "Story and pacing. Use when planning an arc, connecting scenes, cutting filler or checking a cold viewer’s read."
---

# Video narrative

A first-time viewer should understand what changed, why it happened and
why it matters. An object or sensory change can carry the story without
a performer or narrator.

## Narrative Lock

The Producer sets six decisions in the script and storyboard. The worker
carries them into `shotlist.json` (`narrative_lock`).

- **Human truth** — the recognizable friction, desire or physical reality.
- **State shift** — before, visible turn, after.
- **POV and voice** — who experiences it and what would break the tone.
- **Causal spine** — three to five turns connected by conflict (`BUT`) or
  consequence (`THEREFORE`).
- **2 + 2** — the inference the viewer gets to make.
- **Primary misread risk** — the likely mistake and the beat that rules it out.

Give every shot a narrative job (`beat_function` and viewer `delta`).
If removing it changes nothing, cut it. Cover place, cause and reaction.
In multi-scene work, declare `scene` on each shot and a `bridge` at every
change. Allow natural playback time. Kinetic pacing requires a Director
request cited in `pacing_approved_by`. See [shot roles](../../../docs/ad-craft-glossary.md)
for the `beat_function` vocabulary.

## Blind Viewer Read

At R3 (stills strip and animatic) and R4B (draft cut), a fresh reviewer
records what the film communicates on its own, first muted and then with
sound, before comparing it to the lock. Include the apparent category,
turn and any confusion. Flag `NARRATIVE_DEFECT` for a triggered misread,
unclear causal link, filler, voice break or a key cue that fails the
0.1-second mobile recognition test.

- [Story patterns](references/narrative-structures.md) by protagonist and runtime.
- [Scene bridges](references/scene-bridges.md) for coverage, pacing and manifest fields.
- [Diagnostics](references/narrative-diagnostics.md) for ambiguous objects, weak turns or a failed cold read.
