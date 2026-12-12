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
new authorized version. Keep older prompts and takes.

## Campaign deliverables

Work only through the current [checkpoint](workflow.md). Use the
[example](../campaigns/example-product-spot) for formats and `make help` for
commands. Apply the track's exceptions.

- **R0** — Scaffold with `make campaign-init`. Check account and workspace,
  brand and available photos. Collect real photographs in `media/references/`
  before R2 for real sites, brands, products or places supplied by URL.
  Validate draft and active brief with `make brief-check`.
- **R1** — For [commercial research](../.agents/skills/ad-references/SKILL.md)
  return what the Producer can use in the story. Verify timing, coverage
  and [continuity](../.agents/skills/video-consistency/SKILL.md). Align
  `shotlist.json`, `style-bible.md` and [prompts](../.agents/skills/video-direction/SKILL.md)
  with the script and storyboard. Include `test_take_check` for risky shots,
  a viable native finish and live R2–R5 costs within cap.
- **R2** — Record authorized source uploads in `references[].upload_id` when
  first needed. Use `lookbook: []` for complete real coverage. Otherwise
  deliver `qc/lookbook.png`. Prepare each Director pick's `approved_variant`,
  `approved_take` and `approved_upload_id` for the Producer to lock.
  Derive required plates from winners with `variants_requested: 1`.
- **R3** — Stage keyframes from locked references. Record `still.selected_take`
  and enabled audio `selected_file`. Deliver `qc/stills_strip.png` and the
  [animatic](../.agents/skills/video-assembly/SKILL.md). Ingest approved
  stills with the required permissions before motion.
- **R4** — Respect pilot and speech approvals. Keep continuous live action
  on one engine. Record `video.selected_take` and edits. Deliver
  `draft_cut.mp4` and upgrade quotes. Upgrade targets stay `IN_REVIEW` or
  `ITERATING`.
- **R5** — Verify native upgrades and strict batch QA before final
  [assembly](../.agents/skills/video-assembly/SKILL.md). Update selections,
  deliver `master.mp4`, `stems/` and a sanitized spend receipt after render QA.

Compile changed taste with `make memory-compile`. Run `make campaign-check`
at R1B and on revisions. Follow [Higgsfield](../.agents/skills/higgsfield-cli/SKILL.md)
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

Prepare [stage proof](../.agents/skills/video-qa/SKILL.md). Return the candidate
and one neutral pointer to its sources and proof for [fresh review](delegation.md#pre-dailies-visual-critic).
On follow-up log **every** verdict via `qa_media.py log-review` in
`qc/review-log.jsonl` with reviewer ID, asset, version, finding, repair
owner and applicable proof files. Record `--playback-reviewed` only on
explicit confirmation by the reviewer. An unsupported pass requires a
corrected verdict. Confirm logging or repair the handoff.
Submit changed work for fresh review. On macOS open Dailies when ready
if `Auto-open dailies: true`.
