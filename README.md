<p align="center">
  <img src="https://raw.githubusercontent.com/Dankosik/higgsfield-video-harness/main/.github/assets/header.svg" alt="higgsfield-video-harness — Agentic AI commercial and film production studio" width="840" />
</p>

<p align="center">
  <strong>An agentic AI video and commercial production studio for AI coding agents (Claude Code, Codex, Cursor, Antigravity, and more) + Higgsfield CLI + FFmpeg.</strong>
</p>

<p align="center">
  <a href="https://github.com/Dankosik/higgsfield-video-harness/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Dankosik/higgsfield-video-harness/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
  <a href="#prerequisites"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="#prerequisites"><img alt="Zero PyPI Dependencies" src="https://img.shields.io/badge/Dependencies-Python%20stdlib%20%2B%20FFmpeg-2ea44f"></a>
  <a href="#multi-agent-architecture"><img alt="AGENTS.md + Skills" src="https://img.shields.io/badge/AGENTS.md-2%20Roles%20%7C%2018%20Skills-111827"></a>
</p>

<p align="center">
  <a href="#why-this-exists">Why This Exists</a> ·
  <a href="#key-features">Key Features</a> ·
  <a href="#how-it-works">How It Works</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#example-walkthrough">Example Walkthrough</a> ·
  <a href="#supported-models--cost-routing">Supported Models</a> ·
  <a href="#multi-agent-architecture">Architecture</a> ·
  <a href="#commands--scripts">Commands</a> ·
  <a href="#faq">FAQ</a>
</p>

---

Turn a plain-English idea (and optional product photos) into a multi-shot, broadcast-ready **1080p AI commercial or short film**—without wasting credits on random video rolls.

You are the **Director**. Compare real options, describe what feels right and approve each round's spending. Your **Producer** writes the story, watches the cuts and remembers why you chose them. Technical work stays in separate crew threads.

---

## Why This Exists

Generating a single AI clip is easy. Directing a coherent **multi-shot commercial** with AI video models usually breaks in four predictable ways:

| Common AI video problem | How `higgsfield-video-harness` solves it |
| --- | --- |
| **Expensive footage for a weak idea** | Test the decisive moment with its neighbors. Check timing with a still animatic or try an approved motion pilot before producing the rest. |
| **Runaway spending or overwritten takes** | Live quotes, campaign and cumulative round caps, reservation tracking and protection for `LOCKED` assets. Uncertain jobs require reconciliation before a retry. |
| **Characters, products and lighting drifting across cuts** | Approved photos, locked references and checks on both sides of each cut preserve the world of the film. |
| **Broken timing, glitches and uneven sound** | The crew probes the actual media. A fresh reviewer checks playback independently. The Producer watches the whole cut and directs revisions. |

---

## Key Features

- **Direction through editing.** Start with a clear treatment or a feeling. Your Producer develops a point of view, brings you real options where the choice matters and adapts production as the cut develops.
- **Hard Credit Safety & Immutable Locks (`scripts/hf_guard.py`):** Every paid CLI call checks live `higgsfield generate cost`, enforces both a campaign-wide cap and a per-round `--round-cap`, serializes receipts with `flock`, resumes timed-out/failed downloads without double-charging, and refuses to touch `LOCKED` assets.
- **Web Unlimited-First (`0 cr.`) & Native-First Mastering:** Prioritizes `0 cr.` Unlimited runs on `higgsfield.ai` via browser handoff (pausing cleanly for manual login/CAPTCHA), offers separately approved low-cost `720p` CLI drafts (`seedance_2_0_mini`, `kling_4_0_flash`, `wan3_0`) or `seedance_2_5 --draft true`, and graduates approved cuts natively to `1080p` (`seedance_2_5 --draft_job_id --bitrate_mode high`, `kling4_0`, `wan3_0`, `veo3_1`, `cinematic_studio_video_4_0`)—never pixel-upscaling `480p` drafts into `1080p` masters (see [Mastering & Upscaling](.agents/skills/higgsfield-cli/references/mastering-and-upscaling.md)).
- **Story and sound.** [Video narrative](.agents/skills/video-narrative/SKILL.md) helps plan connections, anticipate misreadings and test what the cut communicates in its intended placement.
- **Still animatic.** `make animatic` plays the sequence with selected stills, voices and rough music at zero video credits. Producing those inputs can cost credits.
- **Taste memory.** Keep decisions and reasons in `taste-log.md`. Compile current guidance into `taste-active.md` using explicit `Supersedes:` entries. Long-term changes through `studio-retro` require separate approval.
- **Independent review.** [Media QA](.agents/skills/video-qa/SKILL.md) combines playback, automated probes, contact sheets and native detail checks. A fresh reviewer records a first impression before comparing the cut to the brief. The Producer decides how to respond.
- **Broadcast-Ready FFmpeg Mastering & Stems (`scripts/assemble.sh`):** FPS-locked re-encoded cuts with `lanczos` scaling (no concat freezes or A/V desync), two-pass `-14 LUFS` (`<= -1.0 dBTP`) loudness normalization, and unbaked `media/exports/stems/` (`video_only.mp4`, `diegetic.wav`, `vo.wav`, `music.wav`) ready for NLE finishing or optional Remotion graphics.
- **Zero Third-Party Python Packages:** Runs on pure **Python 3.11+ stdlib**, **FFmpeg/ffprobe**, and **ShellCheck**, backed by a comprehensive offline unit and integration test suite (`make check`).

---

## How It Works

Agree what should stay with the audience and how closely you want to direct.
You can choose each performance, join at key decisions or let the Producer
work within your chosen direction. Change that balance as the film develops.

```mermaid
flowchart TD
    Idea["Idea, reference or existing footage"] --> Brief["Director confirms intent, boundaries and budget"]
    Brief --> Test["Test the most important open question"]
    Test --> Cut["Watch the current cut in context"]
    Cut --> Choice{"What would improve the film?"}
    Choice -->|Different direction| Discuss["Director chooses after seeing the trade-off"]
    Discuss --> Test
    Choice -->|Coverage or rhythm| Edit["Shoot or recut the affected sequence"]
    Edit --> Cut
    Choice -->|Ready| Finish["Director confirms the cut and upgrades"]
    Finish --> Master["Review the complete master"]
    Master -->|Problem| Edit
    Master -->|Director accepts| Delivery["Master, stems and spend receipt"]
```

### What the rounds mean

The [workflow](docs/workflow.md) keeps the familiar rounds for planning,
evidence and credit limits. A production can revisit them. For instance,
a dialogue scene may need an early performance test while the other stills
are still open. A recut of existing footage may already have everything
needed for a first viewing.

| Work | What you can judge |
| --- | --- |
| R0 · Brief | Audience, intent, constraints, your involvement and the campaign cap |
| R1 · Story and quote | What to make, how picture and sound work together and whether it can be finished within budget |
| R2 · Lookbook | Unresolved choices of cast, place, objects and their continuity |
| R3 · Stills and animatic | Sequence, coverage, sound and pacing before committing a batch |
| R4A · Pilot | Whether a risky gesture, performance or transition works in context |
| R4B · Draft | The whole moving cut and what merits a native 1080p upgrade |
| R5 · Delivery | The actual master, including the effect of replacements and final mix |

### What you see at Dailies

At an agreed showing or a consequential choice, the Producer shares the
independently reviewed work, their assessment, what remains unproven,
and the decision they recommend. You see spending, reservations, uncertain
charges, remaining credits and the next quote.

You keep final say. Delegating editorial choices grants no permission to
spend, upload private media, reopen `LOCKED` assets or publish. Each needs
your explicit approval. A return to a round includes prior spend in its cap.
A revision needs an approved new version and quote before regeneration.

---

## Quick Start

### Prerequisites

- **An agent environment** with fresh subagent threads, shared project files and tools to inspect images and play video with audio. See [compatibility](#which-ai-coding-agents-work-with-this-harness).
- **[Higgsfield CLI](https://higgsfield.ai/)** — installed and authenticated (`higgsfield account status`)
- **FFmpeg & ffprobe** — e.g. `brew install ffmpeg` (macOS) or `sudo apt install ffmpeg` (Linux)
- **Python 3.11+** — standard library only (no `pip install` required)
- **ShellCheck** *(optional, required for `make check`)* — `brew install shellcheck` or `sudo apt install shellcheck`

### 1. Clone and verify offline (`0 credits`)

```bash
git clone https://github.com/Dankosik/higgsfield-video-harness.git
cd higgsfield-video-harness

# Runs instruction sync, doc link checks, ShellCheck, mock spend guard,
# synthetic FFmpeg QA/assembly, and the full offline test suite (0 credits)
make check
```

### 2. Scaffold a new campaign

```bash
# Create campaigns/<YYYY-MM-DD>-my-product-spot/ with brief.md, taste-log.md, and media folders
make campaign-init SLUG=my-product-spot BRAND=example-brand
```

If you have real product, brand, or location photos, drop them into:

```text
campaigns/<YYYY-MM-DD>-my-product-spot/media/references/
```

*(Binary media under `campaigns/*/media/` and `campaigns/*/qc/*.png` is gitignored automatically—only human-readable specs, prompts, shotlists, and receipts stay in Git.)*

### 3. Open your coding agent and start directing

Open the repository root in your agent environment and describe what you want the viewer to feel or do.

```text
Let's create a 15-second homepage hero commercial for our new ceramic pour-over kettle.
Product photos are in campaigns/2026-11-20-my-product-spot/media/references/.
No voiceover—quiet morning ritual feel, tactile steam and ceramic sound design, 300 credit cap.
Start R0.
```

Your agent starts with [the studio rules](AGENTS.md), confirms the brief and budget with you, and follows the [campaign workflow](docs/workflow.md). It consults relevant skills and their examples as needed.

---

## Example Walkthrough

The included **Nord Atelier — Soren Weekender 15s Spot** is a planning example. Its locked selections illustrate decisions. Media files are omitted, so it cannot be played or assembled as shipped.

- **Brand identity & reusable taste:** [`brands/example-brand/brand.md`](brands/example-brand/brand.md) and [`brands/example-brand/taste.md`](brands/example-brand/taste.md)
- **Plain-language Director brief:** [`campaigns/example-product-spot/brief.md`](campaigns/example-product-spot/brief.md) (`400 cr.` cap, zero technical jargon)
- **Timed 3-column script (`Time | Video | Audio`) with Mute Test:** [`campaigns/example-product-spot/script.md`](campaigns/example-product-spot/script.md)
- **Continuity-locked storyboard with `Test-take check` on Shot 2:** [`campaigns/example-product-spot/storyboard.md`](campaigns/example-product-spot/storyboard.md)
- **Machine-checked shot manifest & prompt files:** [`campaigns/example-product-spot/shotlist.json`](campaigns/example-product-spot/shotlist.json) & [`prompts/`](campaigns/example-product-spot/prompts)
- **Cumulative Taste Memory after `R2` & `R3` Dailies:** [`campaigns/example-product-spot/taste-log.md`](campaigns/example-product-spot/taste-log.md)

The critical question is whether a full bag looks easy to carry. Once the lift's inputs are approved and locked, try the moving lift between the clasp and departure stills. If the traveler seems burdened, compare a different cut on the first step before buying another take. Recheck when the neighboring shots move.

Here's how an example decision travels into the next assignment.

```markdown
### TL-01 (R2 — Lookbook)

- **Approved / LOCKED:** `lb_traveler_hand` Variant `B` — natural five-fingered bare traveler hand
  emerging from a heavy matte charcoal wool overcoat sleeve under crisp 4600K Nordic morning daylight.
- **More of:** Honest bare skin texture, tactile coarse wool weave, cool limestone bounce fill.
- **Change / Steer:** Keep wrist completely unadorned so the satin-brushed brass clasp stays the sole metallic accent.
- **Never:** Warm sepia casts (rejected Variant `A`) or plastic-sheen skin rendering (rejected Variant `C`).
```

You can test the campaign validators and budget tracker against this fixture offline right now:

```bash
make brief-check CAMPAIGN=example-product-spot
make campaign-check CAMPAIGN=example-product-spot
make budget-status CAMPAIGN=example-product-spot
```

---

## Supported Models & Cost Routing

The harness does not hardcode one model for every job. It checks **live Higgsfield CLI schemas and pricing** (`higgsfield model get`, `workflow get`, `generate cost`) and routes each stage along a 3-tier cost ladder documented in [Model Selection & Benchmarks](.agents/skills/higgsfield-cli/references/model-selection.md) and [Mastering & Upscaling](.agents/skills/higgsfield-cli/references/mastering-and-upscaling.md):

1. **Priority 1 — `higgsfield.ai` Web Unlimited (`0 cr.`):** Uses Unlimited-eligible models in the browser first (with clean manual handoff for login/CAPTCHA), then ingests outputs through `hf_guard.py upload` (`0 cr.`) so downstream shots remain UUID-locked.
2. **Priority 2 — Economy `720p` / Latent Drafts:** Fast, low-credit image (`0.12–0.50 cr.`), `720p` video (`5.0–8.75 cr.`), or `seedance_2_5 --draft true` (`15 cr.`) runs to prove composition, acting, and edit timing without falling into the `480p → 1080p` upscale artifact trap.
3. **Priority 3 — Native `1080p` Finals:** High-fidelity native `1080p` masters (`kling4_0`, `wan3_0`, `veo3_1`, `seedance_2_5 --draft_job_id --bitrate_mode high`, `cinematic_studio_video_4_0 --bitrate_mode high`) reserved strictly for approved `R5` upgrades; pixel upscaling (`topaz_video` Starlight / SeedVR2 / `bytedance_video_upscale`) is restricted to clean `>= 720p` inputs (`<= 2×`) after a 1-shot `1:1` crop pilot.

| Category | Economy Drafts / Fast Options (CLI) | Native `1080p` / Flagship Options (CLI) |
| --- | --- | --- |
| **Lookbook & Stills (`R2`–`R3`)** | `soul_cinematic`, `soul_location`, `soul_cast`, `gpt_image_2_6` (std), `seedream_5_0_flash`, `flux_2`, `product-photoshoot` | `seedream_v5_pro`, `nano_banana_2_1`, `nano_banana_pro`, `flux_3_image`, `kling_image_4_0`, `gpt_image_2_6` (high), `seedream_5_5`, Soul-2 IDs (`text2image_soul_v2`) |
| **Video Motion (`R4`–`R5`)** | `seedance_2_0_mini` (`720p`), `kling_4_0_flash` (`720p`), `wan3_0` (`720p`), `seedance_2_5` (`--draft true`) | `kling4_0` (`1080p` / `video-edit`), `wan3_0` / `wan3_0_prime` (`1080p`), `veo3_1`, `flux_3_video`, `seedance_2_5` (`--draft_job_id`, `--bitrate_mode high`), `cinematic_studio_video_4_0` (`omni_reference`, `--bitrate_mode high`) |
| **Audio: Voice, Music & SFX (`R3`–`R5`)** | VO: `text2speech_v2` (`elevenlabs`, `seed_speech`), `seed_audio` · Music: `sonilo_music` | Multi-speaker dialogue: `elevenlabs_v4` · Score & SFX: `elevenlabs_music_v2_5`, `mirelo_text_to_audio` |

---

## Multi-Agent Architecture

The [Producer](AGENTS.md) stays with you throughout the film. They write the
script, set the visual direction and commission results such as three versions
of a lonely kitchen scene in cold morning light. They judge the actual work,
direct revisions and record your decisions and reasons in the taste log.

- A fresh [worker](.codex/agents/worker-agent.toml) takes the outcome through
  research, quotes, production, recovery and verification within its authority.
  It returns the result, cost, material limits and any decision needed.
  Detailed traces stay with the work.
- A separate [reviewer](.codex/agents/reviewer-agent.toml) inspects the actual
  media and proof read-only. The Producer routes the verdict to the worker
  for logging and repair. Changed work gets fresh review.

The [handoff](docs/delegation.md) works with direct children of the Producer.
No nested agents or shared chat history are required. Independent QA, editorial
judgment and your approval each serve a distinct purpose.

Reviewers watch every video with sound where present, including animatics.
When logging a pass, workers record explicit playback confirmation.
`qa_media.py log-review` enforces `--reviewer-id` and campaign source files
for all passes and `--playback-reviewed` for R4 and R5 alongside the
[media evidence](.agents/skills/video-qa/SKILL.md). Older logs remain readable.

### 18 Bundled Skills ([`.agents/skills/`](.agents/skills))

| Category | Skills |
| --- | --- |
| **By request** | [`idea-refine`](.agents/skills/idea-refine/SKILL.md) · [`grilling`](.agents/skills/grilling/SKILL.md) · [`studio-retro`](.agents/skills/studio-retro/SKILL.md) |
| **Narrative & Commercial Craft** | [`video-narrative`](.agents/skills/video-narrative/SKILL.md) (Narrative Lock, scene bridges and Blind Viewer Read) · [`ad-references`](.agents/skills/ad-references/SKILL.md) · [`ad-concepts`](.agents/skills/ad-concepts/SKILL.md) · [`ad-script`](.agents/skills/ad-script/SKILL.md) · [`ad-storyboard`](.agents/skills/ad-storyboard/SKILL.md) |
| **Production, QA & Mastering** | [`higgsfield-cli`](.agents/skills/higgsfield-cli/SKILL.md) · [`video-direction`](.agents/skills/video-direction/SKILL.md) · [`video-consistency`](.agents/skills/video-consistency/SKILL.md) · [`video-qa`](.agents/skills/video-qa/SKILL.md) · [`video-assembly`](.agents/skills/video-assembly/SKILL.md) |
| **Specialized [production tracks](docs/flows.md)** | [`video-v2v-rewrite`](.agents/skills/video-v2v-rewrite/SKILL.md) · [`video-previz-vfx`](.agents/skills/video-previz-vfx/SKILL.md) · [`hybrid-motion-graphics`](.agents/skills/hybrid-motion-graphics/SKILL.md) · [`performance-ads`](.agents/skills/performance-ads/SKILL.md) · [`youtube-clipping`](.agents/skills/youtube-clipping/SKILL.md) |

---

## Commands & Scripts

Run `make help` at any time to list every target:

| Command | Purpose |
| --- | --- |
| `make check` | Run all offline checks (`check-instructions`, `docs-check`, `memory-lint`, `shellcheck`, unit/integration tests, example campaign validation) |
| `make campaign-init SLUG=<name> [BRAND=<brand>]` | Scaffold a new dated campaign folder with `brief.md`, `taste-log.md`, `taste-active.md`, and gitignored `media/` folders |
| `make brief-check CAMPAIGN=<slug>` | Verify `brief.md` structure, budget policy, and zero technical jargon or unresolved requester questions |
| `make campaign-check CAMPAIGN=<slug>` | Validate `brief.md` + `taste-log.md` (`Supersedes`) + `taste-active.md` freshness + `shotlist.json` invariants and planned spend `<= Campaign cap` |
| `make memory-compile CAMPAIGN=<slug>` | Deterministically compile `taste-log.md` into a conflict-free `taste-active.md` snapshot (`0` LLM tokens) |
| `make memory-lint` | Enforce line caps, ACE engine-memory staleness (`60d`), SIM evolution schema, snapshot freshness, and `review-log.jsonl` validity |
| `make retro-harvest CAMPAIGN=<slug>` | Mine `receipts.jsonl` (CLI + Web Unlimited), `qc/review-log.jsonl`, prompt churn, and `Supersedes` flips for `R6` `studio-retro` |
| `make memory-search Q="<terms>"` | Instant BM25 full-text search (stdlib SQLite FTS5) across `studio/`, `brands/`, and `campaigns/` |
| `make budget-status CAMPAIGN=<slug>` | Detailed ledger, reservations, Web runs, per-round and per-asset totals |
| `python3 scripts/hf_guard.py status --campaign campaigns/<slug> --summary` | Campaign totals only. Separates provider-reported costs, unverified charges (including older receipts) and reservations. The remaining cap accounts for all three. |
| `make lookbook FILES="a.png b.png" OUT=<out.png>` | Stitch images into a labeled `A / B / C` Lookbook or `stills_strip.png` Dailies board |
| `make slice-grid FILE=<sheet.png> OUT_DIR=<dir>` | Split a `2x2` or `3x3` multi-angle sheet (`nano_banana_2_shots`) into standalone PNG tiles before upload |
| `make animatic CAMPAIGN=<slug>` | Build a `0`-video-credit playable `animatic.mp4` from approved stills + VO + rough music |
| `make qa-clip FILE=<mp4> [SHEET=<png>] [CROPS=<png>]` | Probe resolution, FPS, bitrate, `hf_edge_energy`, black gaps, frozen tails, and generate a `3x2` contact sheet + `1:1` native crop strip |
| `make qa-batch FILES="a.mp4 b.mp4" [STRICT=1]` | Audit cross-shot resolution, FPS, non-multiple-of-4 rounding, and `hf_edge_energy` sharpness outliers across `R5` clips before assembly |
| `make qa-voice FILE=<wav> WINDOW=<sec>` | Check active speech bounds (`100ms` RMS) against the shot window so VO never overflows |
| `make assemble CAMPAIGN=<slug> [LUT=<.cube>] [GRAIN=4]` | Assemble selected takes into `-14 LUFS` `master.mp4` (or `draft_cut.mp4`) with optional shared LUT/grain finishing plus unbaked `stems/` |
| `make qa-render FILE=<mp4> [SHEET=<png>] [CROPS=<png>]` | Validate final render loudness (`-14 LUFS ± 1.0 LU`, `<= -1.0 dBTP`), black/frozen frames, sheet, and `1:1` crop strip |

Core mechanical scripts under [`scripts/`](scripts):

- [`scripts/hf_guard.py`](scripts/hf_guard.py) — dual-cap budget guard, lock enforcer, `flock`-serialized receipt ledger, and timeout/download recovery wrapper around `higgsfield` CLI.
- [`scripts/qa_media.py`](scripts/qa_media.py) — deterministic FFmpeg/ffprobe clip, batch, voice, and render QA, `3x2` contact sheets, `1:1` native crop strips, `2x2`/`3x3` grid slicing, and labeled `A / B / C` Lookbook grids (stdlib-only pixel font).
- [`scripts/assemble.sh`](scripts/assemble.sh) — FPS-locked FFmpeg still-animatic and final-master assembler with two-pass `loudnorm`, optional shared 3D LUT + temporal 35mm grain finishing, and clean stem exports.

---

## Repository Layout

| Path | What lives here |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Always-loaded studio rules, guardrails, and context pointers for coding agents |
| [`docs/workflow.md`](docs/workflow.md) | Creative decisions, work in progress, Dailies, revisions and delivery |
| [`docs/delegation.md`](docs/delegation.md) | Fresh dispatch, compact handoffs and independent review |
| [`docs/production.md`](docs/production.md) | Worker responsibilities, technical deliverables and recovery |
| [`docs/grilling.md`](docs/grilling.md) | Clarifying intent, involvement and creative choices |
| [`docs/ad-craft-glossary.md`](docs/ad-craft-glossary.md) | Shared vocabulary across the 4 commercial craft skills (`swap test`, `mute test`, `Continuity Lock`, `test-take check`) |
| [`docs/writing-for-agents.md`](docs/writing-for-agents.md) | Authoring rules for keeping `AGENTS.md`, skills, and roles minimal and mechanically verified |
| [`.agents/`](.agents) and [`.codex/`](.codex) | Skills, references, native roles and Codex + Higgsfield MCP configuration |
| [`studio/`](studio) | Long-term studio memory: Director preferences (`director.md`), ACE model playbook (`engine-memory.md`), and SIM harness evolution log (`evolution-log.md`) |
| [`scripts/`](scripts) & [`tests/`](tests) | Mechanical spend/QA/memory/retro/assembly scripts and stdlib `unittest` suite |
| [`brands/example-brand/`](brands/example-brand) | Example reusable brand identity and graduated taste memory |
| [`campaigns/example-product-spot/`](campaigns/example-product-spot) | Complete living 15-second commercial campaign fixture |

---

## FAQ

### How does it stop an AI agent from burning through my Higgsfield credits?
Every paid campaign command runs through [`scripts/hf_guard.py`](scripts/hf_guard.py), which refuses to execute unless `brief.md` is `active`, queries live `higgsfield generate cost`, enforces both `Campaign cap` and a mandatory per-round `--round-cap`, blocks regeneration of any `LOCKED` asset, caps retries per asset, and resumes timed-out or interrupted jobs without re-submitting them.

### Can I use real product or casting photos instead of generating everything?
Yes. Put real photos in `campaigns/<slug>/media/references/`. Use them where they cover the required views. Private uploads require explicit permission. A photo can settle likeness while a gesture or relationship still needs a performance test.

### Does it support Higgsfield Unlimited (`0 cr.`) generations?
Yes. After you confirm the direction, the worker verifies that the Generate button itself shows Unlimited at zero credits before each run. You handle login or CAPTCHA. Switching to paid work requires your explicit approval.

### Can I finish the edit in DaVinci Resolve, Premiere Pro, or Remotion?
Yes. Every `make assemble` export writes unbaked tracks to `media/exports/stems/` (`video_only.mp4`, `diegetic.wav`, `vo.wav`, `music.wav`) alongside normalized clips. Pure FFmpeg handles standard cuts and mastering by default; when a brief calls for animated kinetic typography, captions, or crisp UI overlays, the workflow hands off cleanly to Remotion.

### Which AI coding agents work with this harness?
The [Codex project configuration](.codex/config.toml) uses [native subagents](https://developers.openai.com/codex/subagents/). Open the trusted project in a new session. Clients without role selection can give a fresh agent the [role file](.codex/agents) as its brief. Check that the host supports fresh contexts, tool access and actual playback. Role instructions govern behavior within the session's permissions. They do not create a separate security sandbox or filter messages automatically. If a capability is missing, the Producer can still develop the story and must flag any blocked production or review.

### Why are generated images and videos not committed to Git?
`.gitignore` automatically excludes `campaigns/*/media/` and heavy `.mp4`/`.wav`/`.png` outputs so your repository stays lightweight and reviewable while keeping every brief, script, storyboard, prompt, taste log, shotlist, and credit receipt (`receipts.jsonl`) version-controlled.

---

## Contributing & License

Contributions are welcome—before opening a pull request, follow [`docs/writing-for-agents.md`](docs/writing-for-agents.md) when editing instructions or skills and verify everything passes offline:

```bash
make check
```

Released under the [MIT License](LICENSE).
