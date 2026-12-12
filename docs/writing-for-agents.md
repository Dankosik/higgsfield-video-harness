# Writing for agents

State the outcome, who depends on it and what would make it unacceptable.
Keep approval boundaries, data formats and evidence that another person or
tool needs. Leave implementation choices open. A useful test is whether a
different, equally good approach would still satisfy the instruction.

## Where guidance belongs

- [AGENTS.md](../AGENTS.md) covers shared authority and entry points. Keep
  model catalogs, flag lists and links into skill references out of it.
- [Workflow](workflow.md) owns campaign decisions and deliverables.
  [Delegation](delegation.md) owns dispatch and the result each caller needs.
  Put technical steps in the [worker guide](production.md) or owning skill.
  Keep the Producer able to commission a result from creative sources alone.
- A skill's description helps the agent recognize the task. Its body explains
  the result and links to the relevant reference for each specialized decision.
  Name the trigger in the link, such as “reverse angles” or “VO overflow”.
- Keep examples, recipes, tuning advice and dated benchmarks in the owning
  skill's `references/`. Treat them as options. Keep hard limits visible where
  the decision is made, even when the example is skipped.
- Link to the owner of a rule. Prefer `make help`, script help, live schemas
  and the [example campaign](../campaigns/example-product-spot) for syntax.

## Compatibility

Use [native roles](../.codex/agents) with `name`, `description` and
`developer_instructions`. Point to the applicable handoff section so the
same file works as a brief when the client lacks a role selector.

`make check-instructions` checks file limits, metadata, references, role contracts
and [Codex configuration](../.codex/config.toml) against the
[project defaults](../.agents/codex-project.toml). Model-invoked skills have
a short “Use when” description. Explicit workflows (`idea-refine`, `grilling`,
`studio-retro`) use `disable-model-invocation: true` and
`policy.allow_implicit_invocation: false` in `agents/openai.yaml`.

`make check` includes instruction checks, Markdown links and anchors,
memory validation, ShellCheck, tests and the example campaign.
