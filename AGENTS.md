# Codex project handoff / Codex 项目交接

## Scope / 研究范围

Assess offline Starlink uplink detection from IQ windows under fixed laboratory conditions. Output YES or NO. Limit conclusions to the tested setup. Read README.md or README.zh-CN.md, docs/data-audit.md, docs/lab-protocol.md and data/README.md first.

仅验证固定实验室条件下的离线检测可行性。首要问题是现有数据能否支持独立验证，以及最少需要补采什么。跨地点、跨设备和上线性能均未验证。

## Next task / 首项任务

Reconcile the published inventory with available evidence. The initial audit lists 43 records, 24 with IQ, 200.05 s retained and zero verified complete blind rounds. Treat these as dated metadata findings. Reuse existing checks and document unavailable evidence explicitly.

1. Record source, grouping, continuity, usable duration, truth reference and eligibility for development or blind evaluation. Keep unverified labels unknown.
2. Check each independent round for T (confirmed target), B (recorded background with target and control absent) and C (real power-overlapping control with target absent on the same receiver chain). Require synchronized independent evidence. Energy alone cannot assign labels.
3. Update docs/data-audit.md with a reproducible count, missing evidence and the smallest concrete request to the lab. Distinguish missing documentation from new captures. Report separate decisions for reader development, model comparison and blind acceptance.

交付时列明可用独立轮数、证据缺口及向主管申请的最小补采清单。若缺少真值，明确哪些结果仍无法验证。实验协议中的统计门槛待确认，不能当作已取得的成绩。

## Implementation and checks / 开发与验收

- Group original captures, sessions, repeated positions and derivatives before slicing. Keep related sources together. Exclude windows crossing gaps. Never use gaps as background or shifted targets as negatives.
- For subsequent reader work use bounded chunks within valid segments. Test boundaries and discontinuities with small fixtures before large files.
- Establish an energy baseline before comparing feature models or a CNN. Fit thresholds and preprocessing on development data only. Keep blind truth with the evaluator.
- Run `python -m unittest discover -s tests -v`. For a local manifest also run `python scripts/check_splits.py data/private/manifest.csv`. Report what ran, what remains unverified and why.
- Keep raw IQ, private manifests, label mappings, filled ledgers and weights out of Git. Clear notebook outputs. Keep both README versions aligned when scope or status changes.

- Follow [the notebook naming standard](notebooks/README.md): `CCVV_<project>_<stage>_<task>.ipynb`. Assign chapters consecutively in actual research order starting at 01, independent of stage code. Each substantive update increments that chapter's generation; minor fixes and naming migrations do not. Place notebooks under `notebooks/`. Rename the current notebook and update the index, links, Colab badges, tests and worklogs in the same commit; scan the entire repository for obsolete references. / 按实际研究进程连续分配章节，重大更新升一代，小修及命名迁移不升代。统一放入 `notebooks/`，升代时同次提交更新所有引用并全库检查旧名。
