# Director Profile & Studio Defaults

Cross-brand Director working preferences loaded at `R0` and Dailies checkpoints.
Keep under 60 lines; private or personal overrides belong in gitignored `studio/director.local.md`.

## Communication & Dailies

- **Decisive presentation:** Present one clear primary recommendation or 2–3 orthogonal `A / B / C` picks — never ask the Director to assemble multi-letter matrix combinations (`A×B×C×D`) when one clean cut already lands.
- **Zero internal jargon at the gate:** Discuss light, texture, pacing, emotion, and plain credit totals — keep model slugs, CLI flags, prompt syntax, UUIDs, and FFmpeg filters internal unless asked.
- **Progress without being asked:** On long generation runs, report in plain words what is done, what is left, and the expected time; say at once when something is needed from the Director. (src: 2026-12-09-birthday-heist)
- **Text goes in the chat:** Paste dialogue and scripts straight into the message, ready to copy, and send videos small enough to open on a phone. (src: 2026-12-09-birthday-heist)
- **Auto-open media:** Open finished Dailies grids and cuts automatically on macOS when `Auto-open dailies: true`.

## Creative & Copy Defaults

- **Restraint over explanation:** Favor confident minimalist endcards — avoid narrow explanatory subtitles beneath a brand wordmark or crutch closing cards when the visual payoff already lands.
- **Mute-first visual storytelling:** Every commercial must read cleanly on mute through physical action and sparse typography; avoid floating price/filter boxes or cluttered on-screen counters unless explicitly requested.
- **Natural target-language copy:** Write crisp, lived-in dialogue and titles in the campaign's target language without corporate clichés or literal parody taglines; honor phonetic pronunciation notes in `brand.md`.
- **Editorial craft:** Prefer pure `0.00s` hard cuts locked to musical bars and real in-camera continuity; never mask continuity breaks with post-production wipes, dissolves, or digital crop-zooms.
- **Calm cinema, never a social-clip edit:** No fast transitions, flashes, or whooshes between scenes. The story is thought through in advance, scenes connect through real shots and sound, clips play at natural speed, and the pace lets a first-time viewer follow. Add linking shots before re-shooting approved ones. (src: 2026-12-09-birthday-heist#TL-16, #TL-20)
- **Sound is half the film:** Plan professional sound design with the script; all speech is in the Director's language with matching lips. (src: 2026-12-09-birthday-heist#TL-19)
- **Real people stay recognisable:** Build the full face and emotion set first, choose the image engine by a side-by-side on the real photos, and keep natural skin. Show lived-in places from several angles with muted natural light, no neon or gloss. (src: 2026-12-09-birthday-heist#TL-02, #TL-08, #TL-11)

## Production & Budget Routing

- **Web Unlimited first (CTA-verified):** Default active-rotation `R2`–`R5` visuals to `0 cr.` Web `Unlimited` on `higgsfield.ai` via the browser subagent only after confirming the **Generate CTA button itself flips to `Unlimited` (`0 cr.`)** (never trust promo badges alone; `MCP`/`CLI`, `Canvas`, and `Supercomputer` are excluded). Route non-Unlimited visuals (e.g., video when Web Unlimited video is inactive) straight to economy native CLI (or `Sub-0.5s 2K Still Montage` for zero-actor kinetic openings only) without empty browser loops, reserving paid CLI for non-Unlimited items (audio/VO/music, inactive-rotation models) or explicit speed requests.
- **Photorealism baseline:** Prefer unretouched 35mm / ARRI live-action and real studio material physics over smooth, painterly, or CGI-looking renders unless a brief explicitly requests stylization.
- **Gated memory evolution:** Raw campaign traces log automatically; edits to `studio/`, `brands/`, `.agents/skills/`, or `scripts/` require `make check` and explicit Director approval.
