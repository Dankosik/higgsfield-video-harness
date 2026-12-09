# Cinematic Editing & Sound

How to cut and mix a narrative film so it plays as cinema rather than a social
clip. Story-side planning (scenes, bridges, pace) lives in
[`scene-bridges.md`](../../video-narrative/references/scene-bridges.md).

## 1. Cuts

- **Default: a plain hard cut** on movement, a look, or a sound. When a cut feels
  empty, the fix is a missing shot or a sound lead; go back to the bridge plan.
- **Reserve for a Director-requested kinetic style:** whip pans, zoom punches,
  white flashes, shape wipes, glitches, speed ramps, and transition whooshes.
- **Fades to black** mark chapters only (two or three in a four-minute film).
- **One authored effect** may be the film's signature (a single custom-composited shot).
  Render that single shot separately and return it as `edit.source_clip`; the
  film itself still assembles through `scripts/assemble.sh`. If a feature is
  missing there, extend `assemble.sh` with a test: a private full-film renderer
  skips every guard in this repository.

## 2. Sound carries the seams

Plan sound with the script, as half of the film.

1. **Places.** Every location has its own ambience bed. Start the next one
   `0.8–1.5s` **before** its picture and let the old one trail `0.3–0.8s`.
2. **Off-screen life.** What left the frame keeps sounding from where it went:
   music muffled behind a closed door, a train approaching before it appears.
3. **Synced effects.** Find the frame of contact in the clip and place the
   sound's attack on it (a door, a cup set down, a footstep). Sample the clip at `6 fps` or
   more; a guess from the prompt text is usually wrong.
4. **Score.** Separate cues per act, each starting and ending on a story event.
   Align a cue that ends hard to the event itself. Leave stretches with no music.
5. **Silence.** Drop everything for about a second before the biggest hit.
6. **Voice.** Music ducks under speech; speech is the loudest steady element.

Keep voice, effects, ambience, and music as separate stems. Level small foley
individually: generated quiet effects can arrive `30–50 dB` below the loud ones.

## 3. Voices

- Deliver the dialogue list to the Director **with the script**: speaker, exact
  line in the film's language, target seconds, tone, and which lines are on-lips.
- **Record first, film mouths second.** Final voices for on-lip lines are locked
  before that shot is generated. Every visible speaker says the scripted line in
  the film's language; everyone else keeps a closed mouth.
- When recordings arrive, match each file to its line (recogniser, or comparison
  with a reference reading), and state any match that is inferred, with its
  timecode, so the Director can confirm it.
- A voice whose age or character contradicts the face is raised as a question.

## 4. Before showing a cut

Watch the whole film once for story and once for detail, through a fresh
reviewer. Check: on-screen numbers and signs stay constant and legible, effects
hit their frames, each scene change reads, no clip is sped up. Say plainly that
levels were measured and that the Director's ears judge the mix. Send a file that
opens on a phone (`< 30 MB`) and keep the high-quality master beside it.

*Done when:* the cut comes from `scripts/assemble.sh`, every seam matches its
planned `bridge`, contact sounds sit on their frames, stems exist, and
`make qa-render` passes.
