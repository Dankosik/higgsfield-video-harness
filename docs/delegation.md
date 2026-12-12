# Delegation and review

## Dispatch

Start a fresh context for each technical outcome and each independent
review. In Codex use `spawn_agent` with `fork_turns: "none"`. Use `agent_type`
to select the
[worker](../.codex/agents/worker-agent.toml) or
[reviewer](../.codex/agents/reviewer-agent.toml) when supported. Otherwise
name the role file in the assignment and have the fresh agent read it and
[AGENTS.md](../AGENTS.md). If fresh dispatch is unavailable, continue only
the creative work and report the missing capability.

Give the result, intended effect, fixed choices, source locations and
boundaries. Include the campaign, round, assigned assets and write scope
when relevant. For editorial tests identify the question, viewing conditions,
current cut, neighboring material and what is temporary. Ask for the actual
options and cut the Producer needs to judge. Relay exact Director permissions,
including any cumulative round cap and authorized private inputs. Default
to no spend, uploads or publication. Leave tool choice, supporting steps
and recovery with the worker.

> Give me three versions of the kitchen scene in cold morning light. She
> should feel alone even in the wide shot. Preserve the approved cast and
> room in the campaign brief. R2, kitchen variants A–C only, local or verified
> free work, no private uploads.

Wait for meaningful changes. Keep follow-ups with the same worker inside
unchanged scope and limits. When replacing a worker, stop overlapping writes
and have its successor reconcile outstanding work first.

## Producer result

Apply this boundary to **every** message and final answer, including failures.
Give status, the answer or links to viewable work, credits spent (separate
pending or uncertain amounts), material limitations and any decision needed.
Send updates only for changes to the plan or decisions that need action.
Escalate only for creative changes, new authority or budget, or a genuine
blocker after viable authorized recovery.

Keep commands, prompts, attempts, IDs, diagnostics and intermediate outputs
in the worker context and scoped files. Leave a durable trail for recovery
and inspection on request. Never paste a technical report into the handoff.

## Pre-Dailies Visual Critic

For each media candidate ready for Dailies, including early tests and
recuts, the Producer starts a fresh read-only reviewer. Pass only the
stage, exact candidate and version, neutral viewing conditions and the
worker's pointer to [primary evidence](../.agents/skills/video-qa/SKILL.md).
Keep the brief, test criteria, builder rationale, prior verdicts and
intended reading out of the first viewing. The reviewer opens campaign
sources after recording that impression. Neither subagent needs to spawn
or contact another.

Send the reviewer's short verdict and identity back to the worker
(`followup_task` in Codex). The worker logs it unchanged, handles repairs
and returns a new candidate for fresh review when needed. Hold Dailies
until logging succeeds. Keep failed or unverified work out. Surface unresolved
concerns for a Director decision. A verdict covers only the reviewed version
and scope. The Producer judges the work personally and owns editorial changes.

## Review result

Identify the exact candidate and version, verdict, material finding with
location and impact, any evidence gap and who can resolve it. Include
the defect class and whether you watched the video with sound if present.
Keep the verdict within the [same boundary](#producer-result).
The [QA rubric](../.agents/skills/video-qa/SKILL.md#verdict) and
`qa_media.py log-review` define valid verdicts and defect classes.
