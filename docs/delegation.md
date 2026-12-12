# Delegation and review

The Root Producer owns campaign state (`brief.md`, both taste files and
`shotlist.json`), records Director approvals and handles recovery.
Give each delegate a fresh context (`fork_turns: "none"` where supported),
its outcome, relevant primary sources and limits. The [roles](../.agents/roles) use the result formats below.

- [Evidence](#evidence-result) answers a factual question read-only.
- [Specialist](#specialist-result) proposes creative work read-only.
- [Worker](#worker-result) executes an authorized unit in disjoint asset,
  prompt and QC paths. Keep binary media in the campaign workspace.
  Reuse only for the same asset, version, paths and round cap. The guard owns shared receipts.
- [Reviewer](#review-result) independently checks the media read-only.

## Pre-Dailies Visual Critic

For R2–R5 media, start a fresh `reviewer-agent` without builder rationale.
Supply the primary materials and evidence for the stage in
[video QA](../.agents/skills/video-qa/SKILL.md). The reviewer returns a
verdict. The Root Producer logs every verdict with `qa_media.py log-review`
including reviewer ID and applicable proof files in `qc/review-log.jsonl`.
Missing proof requires a new handoff. The Director decides taste and sign-off.

## Recovery

A guard refusal or repeated policy block returns `NEEDS_PARENT`. For timeouts,
429s or uncertain submissions, reconcile `receipts.jsonl` with live
`higgsfield generate list --json` or `soul-id list --json` before replacing a
worker or retrying. Resume existing jobs and retry failed downloads locally.
An in-flight reservation is not permission to submit again.

Address the cause of failures within approved retries and spend. For
`ip_detected`, use an original description of the intended visual.
At a limit, report the blocker or remaining concern honestly at Dailies.

## Output Envelopes

### Evidence Result
```text
question: <read-only discovery question>
commands_run: <exact CLI or probe commands>
locators: <paths, model/workflow IDs, receipt ranges>
findings: <exact JSON excerpts, live generate cost, or media metrics>
gaps: <none | missing file, auth gap, or unavailable schema field>
```

### Specialist Result
```text
angle: <concept | script | storyboard | lookbook contrast | prompt repair | anti-IP>
taste_anchors: <TL-NN IDs and LOCKED asset IDs honored>
proposal: <creative options, script/storyboard draft, or prompt text>
tradeoffs: <visual, pacing, or cost trade-off>
gaps: <none | missing brief.md truth or upstream asset>
```

### Worker Result
```text
round: <R2 | R3 | R4 | R4A | R4B | R5>
asset_id: <lookbook id | sNN.still | sNN.video | audio | export>
status: DONE | NEEDS_PARENT
outputs: <media, prompt, and QC paths written inside disjoint scope>
receipts: <reservation_id, job_id or upload_id, credits, attempt>
qa_summary: <qa_media.py JSON summary, contact-sheet/lookbook path, and R5/upscale 1:1 --crops path>
blocker: <none | BUDGET_CAP | asset_locked | POLICY_BLOCK | retry_limit_exceeded | variant_limit_exceeded | reservation_in_flight | error>
```

### Review Result
```text
candidate: <round and exact asset/sheet paths inspected>
verdict: PASS | CONCERNS | FAIL | REVIEW_HANDOFF_INVALID
findings: <anchor, defect class (MEDIA_TECH_DEFECT | VISUAL_DRIFT_DEFECT | TASTE_REGRESSION | CONTINUITY_DEFECT | NARRATIVE_DEFECT | POLICY_BLOCK | BUDGET_CAP | CONCERN | FOLLOW_UP), impact, or none>
evidence_boundary: <files, qa_media.py reports, images and playback inspected, gaps>
reopen_owner: <Worker(<asset_id>) | Root Producer | none>
```
