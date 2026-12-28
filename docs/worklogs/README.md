# Daily Worklogs / 每日任务日志

Use this directory for chronological research and engineering progress records, separate from stable protocols in `docs/` and reviewed results in `reports/`.

此目录记录项目每天实际完成的工作、实验进度、决策、阻塞问题与下一步任务，便于复盘、主管沟通及 Codex 交接。

## Naming / 命名规范

- One Markdown file per working day / 每个工作日一份 Markdown 日志：`YYYY-MM-DD.md`，例如 `2026-12-28.md`。
- Use the date of the actual work in the project's local working timezone. / 使用实际工作日期。
- Copy [TEMPLATE.md](TEMPLATE.md) when creating a new entry. Update the same file for additional work on that date. / 当日新增任务继续更新同一份日志。
- Use links to relevant notebooks, documents, issues and commits instead of duplicating entire outputs. / 使用相对路径或提交链接关联交付物，避免重复存放。

## What to record / 记录内容

1. Daily objectives / 当日目标
2. Completed work and deliverables / 完成工作与交付物
3. Verification and evidence / 验证过程与证据
4. Decisions and rationale / 决策及原因
5. Blockers, missing evidence and limitations / 阻塞点、缺失证据与局限
6. Next steps and acceptance criteria / 下一步任务与验收条件

Record actual outcomes, explicitly distinguish verified from unverified results, and never mark planned work as completed. Keep credentials, private raw IQ, labels, manifests and confidential communications out of Git.

只记录已实际完成、可核验的结果；未完成或未经验证的内容明确标注，不提交敏感数据、凭证及内部私密沟通内容。
