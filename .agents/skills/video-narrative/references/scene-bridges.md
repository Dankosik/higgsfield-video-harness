# Scene Bridges & Cinematic Pacing

Executable spec for any film with two or more scenes (a scene = one place and
time). Use in `R1B` before stills exist, at the `R3` animatic, and at `R4B`.
Sound and cutting mechanics live in
[`cinematic-editing.md`](../../video-assembly/references/cinematic-editing.md).

## 1. Why films turn into a rushed montage

A list of strong moments is not a film. When coverage holds only the moments,
the editor has nothing to place between them and hides the holes with whips,
flashes, and whooshes, then speeds clips up to fit the runtime. Viewers report
it as *"too fast, messy, I don't get what is happening."* The cure is missing
footage and time, planned in `R1B`.

## 2. Plan scenes before shots

1. Split the story into scenes and write one line each: **where, when, who wants
   what, what changes**.
2. Give every scene the coverage it needs to be understood by a first-time viewer:

| Coverage role | Question it answers | Typical shot |
| --- | --- | --- |
| **Place** | Where are we now? | Exterior or wide of the new location |
| **Cause** | Why does the next thing happen? | Insert: a phone lights up, a kettle boils over |
| **Action** | What does the character do? | Medium or following shot in real time; feet, hands, or back when the body tells it better ([Body-led shots](../../video-direction/SKILL.md#core-direction-laws)) |
| **Reaction** | What does it mean to them? | Held close-up after the event |
| **Exit** | How do we leave? | Someone goes out of frame, a door shuts, a train departs |

   Place, cause, and reaction are the ones most often missing. Adjacent shots may
   share a role; a scene that lacks one says why in the storyboard.
3. Write a **bridge** for every scene change and record it on the first shot of
   the new scene in `shotlist.json`:

```json
"scene": "station",
"bridge": {
  "via": "establishing",
  "note": "She checks the clock across the square, then walks toward the entrance.",
  "sound_lead_s": 1.2
}
```

| `via` | What carries the viewer across |
| --- | --- |
| `establishing` | The new place is shown before the action in it |
| `cause` | The last shot triggers the next scene (phone rings -> she leaves the flat) |
| `reaction` | A face looks, decides, or understands; the next scene is what it led to |
| `match_action` | One movement or direction continues across the cut |
| `match_cut` | Same shape, object, or gesture in both frames |
| `sound_lead` | The next place is heard before it is seen |
| `fade_black` | A chapter ends; at most one per act break |
| `screen_reveal` | The picture turns out to be on a screen, page, or mirror in the next scene |

   `scripts/check-campaign.py` rejects a scene change without a bridge.

## 3. A bridge is not filler

The Deletion Test removes shots that add nothing. A shot that tells the viewer
**where we are, why this happens, or how someone takes it** has a delta, even
when nobody does anything spectacular: declare it as `setup`, `breath`, or
`turn`. A walk earns its place when it establishes geography or intent (toward
the platform); it is filler when the viewer already knows both.

## 4. Time

- **Runtime follows story.** Sum the real durations the scenes need, then set
  `target_duration_s`. When the story does not fit, cut a story beat or ask the
  Director for a longer film.
- **Real-time playback.** Clips run at the speed they were generated. Slow motion
  or a ramp is a named story choice for one shot.
- **Pace.** Average shot length `3–4s` for a narrative film, inserts `1.5–2s`,
  key reactions and reveals `3–5s`. The checker fails a multi-scene film below an
  average of `2.5s`; `"pacing": "kinetic"` lifts this only when the Director asked
  for a fast montage, cited in `pacing_approved_by: "TL-NN"`.
- **Contrast.** Accelerate inside a chase or panic, then give a slower scene after it.

## 5. Prove it on the animatic

Before any motion spend, play the `R3` animatic at true shot lengths and have a
fresh reviewer answer per scene: *where are we, why did it start, what changed?*
An answer of "not clear" adds a still now for a few credits; the same gap found
after filming costs a second round of video. Show the Director this animatic and
name the pace and the way scenes connect as the two things to react to.

*Done when:* every scene has place, cause, and reaction covered or waived with a
reason, every scene change carries a `bridge`, `make campaign-check` passes, and
the cold reader can retell the story from the animatic.
