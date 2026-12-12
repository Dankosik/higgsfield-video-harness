# Campaign workflow

Keep the Root Producer with the Director across rounds so decisions retain
their reasons. Use the current [track](flows.md) and its exceptions. The
[example campaign](../campaigns/example-product-spot) shows file formats.

## Dailies and approval

Stop for the Director at each checkpoint. Keep Dailies to one compact message.

- Show the work and say what review caught or what still concerns you.
- Ask about the creative choices that matter now. Offer a recommendation
  or contrasting options the Director can blend.
- Show spent and remaining credits from `make budget-status`. Itemize the
  next round only, separating verified free items from live paid quotes.
  Get direction, a cumulative cap for any spend and specific permission
  for private uploads before proceeding.

Use the [Director's preferences](../studio/director.md) and any private
`studio/director.local.md` overrides. For generated media, require
[independent review](delegation.md#pre-dailies-visual-critic) before Dailies.

## R0 — Brief (0 cr.)

Choose the track once. Ground `brief.md` in account and workspace facts,
`brands/<brand>/{brand,taste}.md` and available photos. For real websites,
brands, products or locations referenced by URL, collect real photographs in
`media/references/` before R2. Text alone cannot establish visual accuracy.

Use `make campaign-init` for a new campaign. The template cap is a proposal.
[Resolve](grilling.md) open creative decisions, seed Taste Memory from the
brand and validate the draft with `make brief-check`. Show the brief, taste anchors and campaign cap.
Only after confirmation set `status: active` and revalidate.

## R1 — Story and quote (0 cr.)

**1A.** For commercials, use [references](../.agents/skills/ad-references/SKILL.md)
unless the Director supplied the angle or examples. Present
[distinct concepts](../.agents/skills/ad-concepts/SKILL.md) or, for other films,
two or three [treatments](../.agents/skills/video-narrative/SKILL.md).
Stop for a choice or blend.

**1B.** Show the timed story and sound plan. Include the speaker, words,
length, tone and visible speech for each line. Keep the
[script](../.agents/skills/ad-script/SKILL.md), [storyboard](../.agents/skills/ad-storyboard/SKILL.md),
`style-bible.md`, `shotlist.json` and initial `prompts/` consistent. Each shot
needs a purpose, coverage, [continuity anchors](../.agents/skills/video-consistency/SKILL.md)
and a viable route from still or draft to final. Account for scene bridges
at natural speed and mark risky shots with `test_take_check`.

Check [live availability and cost](../.agents/skills/higgsfield-cli/SKILL.md)
for R2–R5. `make campaign-check` must pass within the campaign cap.
Confirm story and next round, including any private reference uploads.

## R2 — Lookbook

If real photos cover every hero, character and location, set `lookbook: []`
and skip to R3. Record approved source uploads in `references[].upload_id`
in the first round that needs them.

**2A.** Show a labeled `qc/lookbook.png` with two or three distinct
choices per missing subject within the brief's limit. Record each approved winner's
`approved_variant`, `approved_take` and `approved_upload_id` and lock it.

**2B.** Before R3, cover required reverse angles, reflections, prop states
and expressions with plates derived from the winners (`variants_requested: 1`).
Review and lock each required plate with its approved upload ID.

## R3 — Stills and timing

Use [direction](../.agents/skills/video-direction/SKILL.md) to stage keyframes
from locked references. Record `still.selected_take` and enabled audio
`selected_file`. Show `qc/stills_strip.png` and a zero-video-credit
[animatic](../.agents/skills/video-assembly/SKILL.md) with planned voices
and rough music when enabled. Confirm pace and scene connections with the
Director. Resolve missing coverage, lock approved stills and audio, including
final voices for visible dialogue, and upload the stills before motion.

## R4 — Motion

**4A.** Get approval for reviewed pilots of all shots with `test_take_check`
before the remaining batch. Skip only if none are flagged and the Director approved
batch R4 at Dailies 3.

**4B.** Keep continuous live action on one engine. For dialogue, lock the
speaking performance before cutaways. Record `video.selected_take` and edits.
Show the independently reviewed `draft_cut.mp4` and per-shot native `1080p`
upgrade prices. Confirm rhythm and upgrades. Lock takes kept as-is.
Upgrade targets stay `IN_REVIEW` or `ITERATING` for R5. Bump `version`
when the prompt or parameters change.

## R5 — Delivery

[Master](../.agents/skills/higgsfield-cli/SKILL.md) only approved, unlocked
upgrades. After strict batch QA, update selected takes and
[assemble](../.agents/skills/video-assembly/SKILL.md) the final cut.
Deliver `master.mp4`, `stems/` and the spend receipt after `make qa-render`
and independent review pass. On sign-off lock final assets and set
`status: done`. Offer [R6 studio retro](../.agents/skills/studio-retro/SKILL.md)
for optional, separately approved long-term changes.

## Feedback and revisions

The Root Producer records each reaction and its reason in `taste-log.md`.
Refresh `taste-active.md` with `make memory-compile CAMPAIGN=<slug>`.
Use the compiled decisions for downstream work and the log for history.
Follow the [log format](../campaigns/example-product-spot/taste-log.md).
Resolve conflicts with the Director. Cite overrides with `Supersedes: TL-NN`
or `TL-NN[Category]` when only one category changes.

Keep approved work `LOCKED` unless the Director explicitly reopens it.
For revisions mark only affected assets `ITERATING` in `shotlist.json`,
bump `version` and retain older prompt files. Recheck the campaign, quote
only changed work and get approval before regenerating. The new cumulative
round cap is spend to date in that round plus the approved increment.
