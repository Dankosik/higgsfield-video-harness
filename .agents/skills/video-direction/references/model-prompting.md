# Model prompt calibration and diagnostics

These ranges are starting points for a particular engine and shot.
Use the [current schema](../../higgsfield-cli/SKILL.md) for accepted inputs.

## Model-by-Model Prompt Calibration

| Model / Family | Word Sweet Spot | Preferred Syntax & Prompt Focus | Primary Strength | Failure Mode When Overshot / Misprompted |
| --- | --- | --- | --- | --- |
| `seedance_2_0_mini` / `seedance_2_5` | **30–60w** *(single-shot I2V)* **OR** structured spec *(multi-ref `6–20s` multi-shot)* | Single-shot: concise delta-only over `--start_image`; multi-ref `omni_reference` (`6s` 2-shot or optional `12–20s` 5–7 shot spec with `REFERENCE DECLARATIONS`, `PARAMS`, HEX palette, `LOCK MANIFEST` — see [Seedance Spec Case Study](seedance-spec-case-study.md)) | Multi-ref continuity (up to 30 imgs / 50 refs + `@Audio`), exact `--draft` → `--draft_job_id` 1:1 escalation, shared grain/exposure across multi-shot packs | Restating static appearance on simple `--start_image` I2V causes jitter; omitting room-light bounce/haze makes multi-ref characters look pasted-in |
| `cinematic_studio_video_4_0` | **40–75 words** | Strict separation: optics/light/cast locked in `R3` still + `omni_reference`; video prompt carries micro-beats, camera track, and foley | Flagship multi-ref coherence (up to 30–50 refs) and clean native diegetic foley | Re-describing static scene elements or stuffing >2 beats per 5s blurs hand/product mechanics |
| `wan3_0` / `wan3_0_prime` | **50–80 words** | Literal physical cause-and-effect verbs, weight, fabric/light reaction; zero metaphors | Top natural physics (cloth, water, light), smooth calm single takes, best draft quality/cost | Abstract poetic prose dilutes physical action weight; >100 words softens motion timing |
| `veo3_1` / `veo3_1_lite` | **40–75 words** (3–5 sentences) | Technical DP syntax: focal length, framing, 4-part lighting, single camera move, explicit grounded audio | Atmospheric lighting, shallow DOF, top English native audio, Ingredients & First/Last Frame | Narrative over-explaining >100 words blends clauses and drops camera moves; quoted dialogue without anti-subtitle line burns captions |
| `kling4_0` / `kling_4_0_flash` / `kling_o3` / `kling_3_0` | **60–90 words** (or Master + Shots) | Natural-language sequential action chains; `kling4_0` adds up to 10 image refs + `video-edit` motion lock + `1080p`/`4k` HDR; native Multi-Shot via `[MASTER PROMPT]` + `[SHOT 1..N]` | Best value native `1080p` (`18.75 cr.`), strong action physics, multi-ref consistency, expressive performance & stereo audio | Comma-separated keyword soup; >120 words triggers late-clip action freeze / token exhaustion |
| `flux_3_video` | **40–70 words** | Editorial photography optics, color palette, motivated lighting, single calm motion beat | Crisp FLUX 3 color science & fashion/editorial texture (`720p`–`4k`) | Over-packing rapid multi-beat choreography or mixing `image_references` with `video_references` (mutually exclusive) |
| `minimax_h3` / `minimax_h3_max` | **45–75 words** | `[Camera] + [Subject + Gaze Anchor] + [Physical Event] + [Light/Sound]`; strict One-Move Rule | High facial likeness retention, nuanced expression, coherent body physics | Missing Gaze Anchor triggers lens stare; compound camera moves warp background |
| Runway Gen-4 / Gen-4.5 *(external)* | **30–60 words** (I2V) | **CCR** (`Camera -> Character -> Reaction`), strictly positive phrasing, zero static re-description | Crisp sequential I2V motion following over clean keyframes | Inline negative prompts backfire; source still defects magnify in motion |
| Luma Ray 3 / 3.2 *(external)* | **40–70 words** | Direct transformation intent paired with Start/End keyframes and `cref` | Reasoning-driven keyframe bridges and surgical scene modification | Packing unrelated events into one pass breaks interpolation |
| LTX-2 *(external)* | **60–110 words** (4–8 sentences) | Strictly **one flowing present-tense paragraph**, chronological order with interwoven audio | Fast chronological audio-video takes | Bullet lists, comma tags, or past tense stall motion calculation |
| Sora 2 *(external)* | **50–90 words** | Counted action beats (`takes four steps, pauses, pulls curtain in final second`) + material physics | Coherent multi-second temporal continuity and physical interaction | Vague single verbs (`walks`, `jumps`) cede choreography to random rewrites |

## Language and structure

English descriptions of movement, light and sound often work well.
Keep spoken lines in the target language and attribute them to the
speaker. Use a short paragraph for a single action or labeled sections
for several shots. [Prompt examples](prompt-patterns.md) illustrate both.

Describe the desired physical state where possible. Explicit exclusions
can help suppress score, subtitles and technical artifacts when supported.

## Symptom-to-Fix Prompt Diagnostics

Changing only the failed detail can help isolate a defect. On a long
structured prompt an inline `CRITICAL CORRECTION` beside the drifting
subject can preserve the rest of the take.

| Observed Defect on Clip / Contact Sheet | Root Cause | Surgical Prompt / Conditioning Fix |
| --- | --- | --- |
| **Face, wardrobe, or product morphs in I2V** | Video prompt re-described static frame details OR camera move is too aggressive | Strip static appearance/background text from the video prompt; keep only motion delta; keep original source UUIDs in `--image_references` |
| **Subject stares awkwardly into the lens** | Training-data prior (vlogs/interviews) without a specified eyeline | Add an explicit Gaze Anchor (`eyes focused down on the clasp, looking off-camera left, never looking at the camera`) |
| **Action rushes, collides, or freezes near the end** | Beat overload (>2 beats per 5s) OR prompt exceeded model word sweet spot | Cut to 1–2 counted physical beats inside the model's sweet spot; break complex choreography into separate shots |
| **Plastic / glossy "AI look"** | Empty buzzwords (`cinematic`, `hyperrealistic`, `4k`) without real optics, motivated light, or secondary physics | Replace buzzwords with focal length (`35mm`/`50mm`), 4-part motivated lighting, matte surface cues, and secondary physics (dust, cloth weight, breathing) |
| **Subject looks cut-out / composited ("AI sticker") in multi-ref scene** | Model added flattering studio key/rim light or cleaner blacks than the background plate | Add **Room-Light Integration** ([Prompt Patterns](prompt-patterns.md)): upward floor/table bounce, shared lens-to-subject haze with lifted blacks, ambient room tint in skin, and remove artificial rim/key/god-rays |
| **Actor overacts, flashes cheesy smile, or reacts to camera** | Vague emotional directive (`happy`, `relieved`) or missing restraint/gaze bounds | Direct **Restraint & Duration Acting**: hold gaze past reading duration + tiny anatomical release (single nasal exhale, subtle jaw unclench) paired with alive-gaze safety (`engaged gaze, one slow natural blink`); use slightly-late handheld over gimbal polish |
| **Burned-in gibberish subtitles on dialogue shot** | Quoted speech triggered on-screen text rendering | Switch from `"..."` to colon syntax (`Character says in natural <Lang>: ...`) and append `No subtitles, no captions, no on-screen text.` |
| **Unwanted generic background music** | Audio layer left unspecified or purely negative without concrete diegetic sound | Specify concrete foley + room tone first, then close with `NO MUSIC. NO BACKGROUND SCORE. Native diegetic sound only.` |
| **Color or texture bleeds between two objects** | Multi-subject attribute bleeding inside one long clause or too many reference images (`> 5`) | Reduce to one primary subject, prune `image_references` to **2–4 visible essentials (max 5)** with explicit isolated `@ImageN` roles, and lock isolated pigments on the `R3` still |
| **Silent failure / `ip_detected` moderation block** | Franchise, celebrity, director, brand cue, real human face on `Seedance 2.0/2.5`, OR tight frontal portrait false-positive on `cinematic_studio_video_4_0` | Decompose IP into raw materials/light; route consented real actors on Seedance to `kling4_0` / `kling3_0_motion_control` / `soul-id` / `intone`, and route tight frontal portrait I2V takes rejected by `cinematic_studio_video_4_0` to `wan3_0` (`17.5 cr.` `1080p`) or `kling4_0` (`18.75 cr.`) |

### Domain Diagnostics Router

For defects rooted outside prompt phrasing, use the canonical owner table:

- **Camera drift, rubber walls, preset conflicts, pan shimmer, or abrupt clip stops** → [Camera Failure Diagnostics](camera-control.md#6-camera-failure-diagnostics)
- **180° room flips, mirror clones, scale drift, lighting bake-in, living-photo ref overload, grid bleed, or prop morph** → [Spatial & Prop Failure Diagnostics](../../video-consistency/references/locations-and-props.md#6-spatial--prop-failure-diagnostics)
- **Head-turn face morphs, alien teeth, wide-shot face collapse, eyelid twitch, multi-cast face swap, or mid-clip face drift** → [Face & Expression Failure Diagnostics](../../video-consistency/references/characters-and-expressions.md#6-face--expression-failure-diagnostics)
- **`R5` upscale halos, ringing, muddy faces, non-standard dimensions, or low-bitrate softness** → [`R5` Deterministic Failure Recovery](../../higgsfield-cli/references/mastering-and-upscaling.md#3-step-by-step-r5-mastering--verification-runbook)
