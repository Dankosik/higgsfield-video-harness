# Production tracks

At R0, choose the first matching track for the main deliverable. Use the
request, footage and references. Describe the choice plainly. Ask only if
competing interpretations change what the Director will receive.

| Main goal | `production_track` | Guidance |
| --- | --- | --- |
| Keep a filmed performance while changing the shot | `v2v_one_take` | [Live-action rewrite](../.agents/skills/video-v2v-rewrite/SKILL.md) |
| Stage complex action, creatures, impossible geometry or live plate effects | `previz_3d_vfx` | [Previz and VFX](../.agents/skills/video-previz-vfx/SKILL.md) |
| Combine filmed or generated visuals with editable UI, type or graphics | `hybrid_motion_launch` | [Motion graphics](../.agents/skills/hybrid-motion-graphics/SKILL.md) |
| Test social ad angles in static and vertical formats | `performance_ads` | [Performance ads](../.agents/skills/performance-ads/SKILL.md) |
| Produce a faceless episode or repurpose long footage | `youtube_and_clipping` | [YouTube and clipping](../.agents/skills/youtube-clipping/SKILL.md) |
| Build a commercial, promo or narrative film from scratch | `scratch_cinema` | [Campaign workflow](workflow.md) |

Keep `production_track` consistent in `brief.md` and `shotlist.json`.
After activation, change it only on an explicit Director request recorded
in `taste-log.md`. Every track retains the [studio boundaries](../AGENTS.md),
independent review and campaign assembly checks.

## Mixed projects

Record additional work in `sub_flows` in both files. Use the linked skill
only for the affected shot or stage, keeping the main track intact.

- [`remotion_overlays`](../.agents/skills/hybrid-motion-graphics/SKILL.md) for graphics, captions and endcards.
- [`vfx_hero_shot`](../.agents/skills/video-previz-vfx/SKILL.md) for isolated blocking or compositing.
- [`v2v_rescue_or_recam`](../.agents/skills/video-v2v-rewrite/SKILL.md) for a performance-preserving change.
- [`shorts_cutdown`](../.agents/skills/youtube-clipping/SKILL.md) for vertical cuts from a signed-off master.
