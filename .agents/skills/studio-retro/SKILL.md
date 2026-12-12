---
name: studio-retro
description: "Propose lasting studio, brand or harness changes from a finished campaign."
metadata:
  invocation: user
  kind: workflow
disable-model-invocation: true
---

# Studio retro (R6)

Show what the campaign taught us that could change the next one.
Delegate evidence gathering, comparison of failed and successful prompts
and validation to a worker using `make retro-harvest CAMPAIGN=<slug>`,
review findings and taste changes. Judge proposed lessons against the
Director's reasons. Leave one-off plot details in the campaign.

| Lesson | Destination |
| --- | --- |
| Working preference across brands | [Director profile](../../../studio/director.md) |
| Durable brand preference | `brands/<brand>/taste.md` |
| Model or channel observation | [Engine memory](../../../studio/engine-memory.md) with evidence, verification date and helpful/harmful counts |
| Defect in two or more campaigns or verified mechanical failure | Owning script or skill and [evolution log](../../../studio/evolution-log.md) with a retirement condition. Mark any corresponding engine entry `graduated_to_code`. |

Propose focused additions, corrections, counter updates and retirements.
Resolve contradictions and cite `<slug>#TL-NN` with absolute dates.
For private work, use only neutral examples and `private campaign (YYYY-MM)`
in tracked files. Keep exact provenance in the private taste log.

Present one compact diff with fresh compiled taste and a passing `make check`
(includes `make memory-lint`). Finalizing any change requires explicit
Director approval.
