---
name: higgsfield-cli
description: "Production worker. Use for Higgsfield model choice, Web Unlimited, quotes, uploads, generation and mastering."
---

# Higgsfield

Verify the current account, model or workflow schema, constraints and
implicit defaults such as duration and prompt language. Use live
`generate cost` for CLI quotes. Supply cost parameters or existing upload
IDs only. Local paths can silently upload files.

## Campaign execution

- Use available browser tools on higgsfield.ai for eligible visuals.
  Confirm the round and verify the Generate button itself says `Unlimited`
  (`0 cr.`) before each run. Badges, CLI, MCP, Canvas and Supercomputer
  do not qualify. Leave login and CAPTCHA to the Director.
- If free generation is unavailable, the queue stalls or the Director requests
  speed, quote economy CLI drafts or native finals. Spending and private uploads require
  [explicit approval](../../../AGENTS.md).
- Use `scripts/hf_guard.py` with an active brief. Paid jobs require
  `preflight` and `run` with `--round`, cumulative `--round-cap` and matching
  `--version`. Only Lookbook jobs use `--variant`. Respect the campaign cap,
  variant allowance and `Max auto-retries/asset` per variant and version.
  Never bypass a refusal.
- Record Web generations with `log-web`, tracked uploads with `upload --round`
  and check reservations with `status`. [Reconcile](../../../docs/production.md#recovery)
  uncertain jobs before retrying.

## Mastering

Plan a native 1080p route before drafting. Use high bitrate where supported.
Never pixel-upscale a 480p draft.
For an engine change or upscale, verify one risky shot at 1:1 before batching.
Upscaling requires clean native inputs of at least 720p, at most 2× enlargement
and all [six eligibility checks](references/mastering-and-upscaling.md#4-the-6-rule-upscale-gate-all-6-must-pass-for-path-5).

## Lookups

- [Model comparisons and Web availability](references/model-selection.md)
  and [dated studio observations](../../../studio/engine-memory.md).
- [Endpoints and Web-only controls](references/endpoints.md).
- [Guard commands and CLI parameter conflicts](references/live-workflows.md).
- [Draft reuse, native finals and upscale diagnostics](references/mastering-and-upscaling.md).
