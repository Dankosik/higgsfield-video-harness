# Scene bridges and pace

When viewers lose track of time or place, look for a missing piece of
coverage. A transition effect rarely tells them why the scene changed.
See [editing and sound](../../video-assembly/references/cinematic-editing.md)
for audio examples.

## Coverage by purpose

| Coverage role | Question it answers | Typical shot |
| --- | --- | --- |
| **Place** | Where are we now? | Exterior or wide of the new location |
| **Cause** | Why does the next thing happen? | Insert: a phone lights up, a kettle boils over |
| **Action** | What does the character do? | Medium or following shot in real time; feet, hands, or back when the body tells it better ([Body-led shots](../../video-direction/references/prompt-patterns.md#body-led-shots)) |
| **Reaction** | What does it mean to them? | Held close-up after the event |
| **Exit** | How do we leave? | Someone goes out of frame, a door shuts, a train departs |

Place, cause and reaction can share a shot. An intentional omission
can be explained in the storyboard.

## Manifest example

The first shot in a new scene carries the bridge.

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

A `sound_lead` needs a positive `sound_lead_s` of at most four seconds.
A walk to the platform earns its time when it establishes the geography
or the character's decision.

## Timing

A narrative cut might average 3–4 seconds, with shorter inserts and
longer reactions. For the applicable cinematic tracks, `make campaign-check`
enforces a 2.5-second minimum average on multi-scene or long cuts and
requires scene IDs from 12 shots or 45 seconds. Kinetic pacing requires
the Director's request in `pacing_approved_by`, such as `TL-03`.

If a scene needs more time, cut a beat or discuss a longer film. At
the animatic, a useful cold read asks where we are, why the scene
started and what changed.
