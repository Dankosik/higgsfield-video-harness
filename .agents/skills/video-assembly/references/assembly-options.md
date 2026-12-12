# Assembly options

## Rapid still montages

For a kinetic product opening, a series of real 2K angles can play at
less than half a second each with `still_only` and zero video credits.
Try a frontal view, overhead, low three-quarter and tight profile.
At 120 BPM and 24 fps a beat is 12 frames. A sequence of 12, 8, 6 and
4 frames can accelerate into a longer moving hero shot.

## Shotlist edits

For an alternate sequence, keep an edit copy of the current shotlist in
`media/work/`. Feed it to `scripts/assemble.sh` via `--manifest` with the
original campaign directory (`--campaign`), distinct `--out` and
`--stems-dir` paths. Use it only to assemble the assigned material.
Keep temporary substitutions identifiable. Record any accepted edit in
the canonical shotlist with the Producer before finishing.

- **Per-shot editing in `shotlist.json` (`shots[].edit`) & mixed `still_only`:**
  - `source_clip` + `trim_in` / `trim_out` — **Partial-Take Harvesting** (slice
    the cleanest 2–4s windows out of `batch=2–4` or `15–30s` `Seedance 2.5`
    takes, and trim weak 1–2s handles cleanly).
  - `crop_4k_punchin` (`center_2x` / `left_2x` / `right_2x` / `w:h:x:y`) — pull
    a crisp `1080p` close-up out of a native `4K` wide take at `0 cr.`
  - `grade` (`brightness`, `contrast`, `saturation`, `gamma`, `wb_r`, `wb_b`) —
    per-shot pre-LUT exposure/WB matching so different scenes/engines unify
    before the shared `--lut`.
  - `fade_out_black_s` (`<= 2.0s`) — clean end-of-shot fade to black (endcard).
  - **Mixed `still_only` + video manifests:** In manifest mode (non-`--animatic`),
    `scripts/assemble.sh` natively mixes `"still_only": true` shots (or
    omitted/`null` `video` when `still.selected_take` is set) with regular video
    shots in one `make assemble` pass (normalizing stills to `TARGET_W×TARGET_H @
    TARGET_FPS` + silent 48kHz stereo).
- `scripts/assemble.sh` locks clips to `shotlist.json`'s `fps_target` (falling
  back to Clip 1's probed FPS when omitted), scales with `flags=lanczos`, and
  warns whenever clip resolutions or native FPS diverge across inputs (fix
  `1918×1080` upscales or `30fps` takes in a `24fps` cut at the source rather
  than masking with pillarbox padding or pulldown judder). Pass `--bpm <N>` to
  verify alignment against an absolute musical clock (when edits add frames,
  extend music by repeating whole beats on-beat rather than regenerating).

## Dialogue and levels

The voice probe reports speech onset and internal pauses. Trim dead air
with `audio.voiceover.tracks[].trim_start_s` and `trim_end_s`. For quick
dialogue try 0–0.12 s handoffs or start the next line 0.1–0.2 s early
with overlapping `start_s`. A 0.35–0.65 s gap can give a joke room.

The assembler keeps VO at 1.0, effects at or below 0.20 and music at
or below 0.16 under VO (0.35 without it). `DUCK_MUSIC=1` adds sidechain
ducking. Two-pass loudness normalization targets −14 LUFS.

## Finishing

- Every `make assemble` exports clean unbaked `media/exports/stems/`
  (`video_only.mp4`, `diegetic.wav`, `vo.wav`, `music.wav`, normalized clips).
- **Finishing unification:** When blending native `1080p` footage across engines
  or polishing a theatrical cut, balance per-shot `shots[].edit.grade`, then
  apply a shared 3D LUT and subtle temporal 35mm grain directly at `0 cr.` via
  `make assemble CAMPAIGN=<slug> LUT=<grade.cube> GRAIN=4 [OVERLAY=campaigns/<slug>/media/work/overlay.mov] [DUCK_MUSIC=1]`,
  OR grade exported `stems/` in DaVinci Resolve (optionally expanding
  `1920×1080` clips via `topaz_hyperion_2_5` 10-bit ProRes/EXR first; see
  [Mastering & Upscaling](../../higgsfield-cli/references/mastering-and-upscaling.md)).

[Hybrid graphics](../../hybrid-motion-graphics/SKILL.md) covers overlays.
Web Supercomputer can prototype motion cards but has no Unlimited toggle
or pre-generation alpha, ProRes, WebM or 60 fps selector in the recorded UI.
Local Remotion, After Effects or an RGBA renderer can produce transparent
type, SVG motion and caption layers. `--overlay` accepts transparent
ProRes 4444, WebM or PNG. `--endcard` appends a normalized closing card.
