# Media probes and review records

Use `--json` to save machine-readable reports for review
(`make qa-*` runs the same checks for human output):

- `scripts/qa_media.py clip <mp4> --sheet <png> [--crops <png>] [--crop-focus thirds|center|left|right] [--locked-still] [--drift-threshold <float>] --json` (`make qa-clip`) — probes resolution, FPS, codec, duration, `video_bitrate_kbps`, `hf_edge_energy` (Laplacian sharpness proxy), audio, black gaps (`>= 0.5s`), `frozen_tail`, `fully_static_clip`, full-FPS **temporal stutter & motion-jerk telemetry** (`duplicate_frame_ratio`, `stutter_events`, `motion_jerk_spikes`), warns on `non_div4_dims` (`1918×1080` / `854×480` incompatible with `topaz_hyperion_2_5`), `non_standard_dimensions`, and `low_video_bitrate`, writes a `3x2` contact sheet, and—when `--crops` is passed—writes an **unscaled `1:1` native-pixel 3-frame crop strip** (default `thirds` sweeps left/center/right). With `--locked-still`, suppresses static-frame errors on intentionally locked living stills, compares the opening anchor against `60%`/`80%`/`95%` frames on an `8x8` grayscale grid (`locked_still_check`), and fails with `locked_still_drift` when late tiles exceed `--drift-threshold` (default `12.0`).
- `scripts/qa_media.py batch <clip1> <clip2> ... [--strict] --json` (`make qa-batch`) — audits cross-shot resolution, FPS, `non_div4_dims` / non-multiple-of-4 dimensions, low `1080p` bitrate, `hf_sharpness_outlier` (`> 1.5×` clean median), **`inter_shot_luma_jump`** (`> 95` exposure jump across cuts), and **`bitrate_disparity`** (`> 4.0×` starved draft next to flagship) before `make assemble`.
- `scripts/qa_media.py pixel-diff <processed.mp4> --plate <source.mp4> [--windows "2-7,12-17"] [--tolerance 3.5] --json` (`make qa-pixel-diff`) — verifies untouched pass-through frames outside active VFX/V2V windows match the source plate (catches silent AE/FFmpeg color-management darkening).
- `scripts/qa_media.py voice <wav> --window <sec> --json` (`make qa-voice`) — checks 100ms RMS active speech bounds (`speech_start`, `speech_end`) against the target window and flags `leading_silence` (`>= 0.25s`) or `long_internal_pause` (`>= 0.45s`) for dialogue cadence tuning.
- `scripts/qa_media.py render <mp4> --sheet <png> [--crops <png>] [--verify-slices-dir <dir>] --json` (`make qa-render`) — enforces `-14 LUFS (±1.0 LU)`, `<= -1.0 dBTP`, and `non_div4_dims` warnings on `draft_cut.mp4` / `master.mp4`, and (when `--verify-slices-dir` is passed on masters `> 20s`) stream-copies `<= 20s` `part_XX.mp4` slices for fast `reviewer-agent` playback.
- `make lookbook FILES="..." OUT=<png> LABELS="A,B,C"` — burns visual badges onto tiles for `R2` Lookbooks and `R3` stills strips.
- `scripts/qa_media.py slice <sheet.png> --out-dir <dir> --rows 3 --cols 3 [--trim 4] --json` (`make slice-grid`) — splits `2x2`/`3x3` multi-angle sheets (`nano_banana_2_shots`) into standalone PNG tiles before upload.
- `scripts/qa_media.py log-review --campaign <dir> --round <R> --asset <id> --version <n> --reviewer-id <id> --verdict <verdict> --defect-class <class> --summary "..." --json` appends the independent verdict to `qc/review-log.jsonl` under `flock`.

A campaign `PASS` requires reviewer identity, brief, shotlist and active
taste or source log. R4 (including pilots and drafts) and R5 additionally
require existing `--qa-report` and `--sheet` files and `--playback-reviewed`.
R5 also requires `--crops`. The playback flag records the reviewer's explicit
confirmation. A file check cannot verify what someone saw or heard.
