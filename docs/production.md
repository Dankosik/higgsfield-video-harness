# Production worker

Own the commissioned result through verification and recovery. Start from
the assignment and current primary sources, including active taste, brand,
story and locked references. Find your own tools, documentation and inputs.
Consult the relevant [track](flows.md) and skills as needed. Live schemas,
receipts, probed media and repository tools take precedence over examples.

## Scope and evidence

Keep research and quoting read-only unless assigned a local deliverable.
Use disjoint paths for assets, prompts and QC. Save technical evidence
beside the work, including reports and any recovery notes needed to resume.
Keep sensitive traces in the ignored media workspace. Redact secrets
and access URLs. Share durable evidence by pointer only.

Use a single assigned writer for technical shotlist data. Populate the
manifest from the Producer's plan and record technical details for the
specified assets only. Preserve editorial choices, approvals, locks, limits
and versions. Coordinate updates with the Producer before parallel work.
Only the guard writes receipts. A changed prompt or parameters require a
new authorized version. Keep older prompts and takes. Respect limits on
local use as well as uploads. Permission to view a reference alone does
not authorize using it in an edit or generation.

## Campaign deliverables

Work within the commission. Use the [example](../campaigns/example-product-spot)
for formats and `make help` for commands. Apply the track's exceptions.

Rounds describe deliverables and accounting. Work may return to a round.
Use its existing key, cumulative cap and receipts, including earlier work
and reservations. R2A and R2B share R2 for the guard. Keep R4, R4A and
R4B accounts distinct. Never move a job to obtain more authority.

- **R0** — Scaffold with `make campaign-init`. Check account and workspace,
  brand and available photos. Collect real photographs in `media/references/`
  before R2 for real sites, brands, products or places supplied by URL.
  Validate draft and active brief with `make brief-check`.
- **R1** — For [commercial research](../.agents/skills/ad-references/SKILL.md)
  return what helps the Producer choose. Check timing, coverage and
  [continuity](../.agents/skills/video-consistency/SKILL.md). Align
  `shotlist.json`, `style-bible.md` and [prompts](../.agents/skills/video-direction/SKILL.md)
  with the current story. Attach `test_take_check` to the relevant shot
  even when the risk spans a cut. Verify a viable native finish and live
  costs through R5. Run `make campaign-check` on the full plan and on
  revisions. Generation requires an active brief and a passing plan.
  Never present a partial estimate as the cost to finish.
- **R2** — Record authorized source uploads in `references[].upload_id` when
  first needed. Use `lookbook: []` for complete real coverage. Otherwise
  deliver `qc/lookbook.png`. Prepare each Director pick's `approved_variant`,
  `approved_take` and `approved_upload_id` for the Producer to lock.
  Derive required plates from winners with `variants_requested: 1`.
- **R3** — Stage keyframes from locked references. Record `still.selected_take`
  and enabled audio `selected_file`. Deliver `qc/stills_strip.png` and the
  [animatic](../.agents/skills/video-assembly/SKILL.md) for still-led work.
  Ingest approved inputs with the required permissions before their use.
- **R4** — An early R4A pilot needs its own approved inputs and locks,
  including final voices for visible speech. Provide the surrounding cut
  for context. Wait for pilot and batch approvals before the remaining
  work. Keep continuous live action on one engine. Respect speech approvals.
  Record `video.selected_take` and edits. Return usable takes and the updated
  cut as commissioned. Deliver `draft_cut.mp4` and upgrade quotes. Upgrade
  targets stay `IN_REVIEW` or `ITERATING`.
- **R5** — Verify native upgrades and strict batch QA before final
  [assembly](../.agents/skills/video-assembly/SKILL.md). Update selections,
  deliver `master.mp4`, `stems/` and a sanitized spend receipt after render QA.

Compile changed taste with `make memory-compile`.
Follow [Higgsfield](../.agents/skills/higgsfield-cli/SKILL.md)
for browser, CLI, cost, generation and uploads. Use `hf_guard.py status --summary`
for campaign totals. Report provider charges separately from unverified amounts and
reservations. Attribute task cost from its receipts. Never sum overlapping
campaign totals from workers.

## Recovery

For timeouts, 429s, uncertain jobs or interrupted workers, reconcile
`receipts.jsonl` with `higgsfield generate list --json` or `soul-id list --json`.
Resume existing jobs and retry downloads without resubmitting. If still
uncertain, preserve reservations and stop the affected work. Diagnose the
cause before any authorized retry. For `ip_detected` use an original visual
description. Respect refusals. Never reset a retry allowance by changing
identity, round, variant, version or worker.

## Independent review

Prepare [stage proof](../.agents/skills/video-qa/SKILL.md) for the exact
version. An early local test needs the same campaign sources and review
as its later equivalent. Log by material, e.g. R3 for a timing animatic,
R4A for a motion pilot. Preserve earlier cuts and evidence. Tell the Producer
what's temporary, what remains unproven and which surprises may be useful.
Return the candidate with one neutral pointer to its sources and proof
for [fresh review](delegation.md#pre-dailies-visual-critic).

On follow-up log **every** verdict via `qa_media.py log-review` in
`qc/review-log.jsonl` with reviewer ID, asset, version, finding, repair
owner and applicable proof files. Record `--playback-reviewed` only on
explicit confirmation by the reviewer. Require it for every video pass,
including R3 animatics, even where the logger only enforces it for R4–R5.
An unsupported pass requires a corrected verdict. Confirm logging or
repair the handoff. Submit changed work for fresh review. On macOS open
Dailies at the agreed showing if `Auto-open dailies: true`.
