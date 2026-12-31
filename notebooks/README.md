# Notebooks / 实验笔记本

This directory contains Jupyter/Colab notebooks for data exploration, reproducible experiments, evaluation and reporting.

Record daily notebook-related work and link to the relevant files in [daily worklogs](../docs/worklogs/README.md). / 每日 Notebook 开发进度请记录在[任务日志](../docs/worklogs/README.md)，并链接相关文件。

## Notebook naming standard / 统一命名规范

**Scope / 适用范围:** All project notebooks (`.ipynb`). Use the same four-digit, two-part numbering convention in every project's `notebooks/` directory.

```text
CCVV_<project>_<stage>_<task>.ipynb
```

The first two digits are the chapter/stage number (`CC`); the last two digits are the generation/version within that chapter (`VV`). Keep all four digits contiguous and zero-padded. / 前两位为阶段或章节编号，后两位为本章节的版本代数；共四位数字，连续书写，不足两位时补零。

| Field | Rule / 规则 | Example |
| --- | --- | --- |
| `CC` | Two-digit chapter ID, stable across generations; order chapters by workflow. / 两位章节编号，跨版本保持不变，按工作流程排序。 | `04` |
| `VV` | Two-digit generation number, starting at `01`; increment within the chapter for each distinct generation. / 两位版本代数，从 `01` 开始，本章节每产生一代递增。 | `01` |
| `project` | Stable lowercase English project slug; hyphen-separated words. / 项目固定英文简称，小写、连字符分词。 | `starlink-uplink` |
| `stage` | Controlled stage code matching the assigned chapter. / 与章节对应的阶段代码。 | `feature` |
| `task` | Specific notebook purpose; lowercase English, hyphen-separated. / 描述具体任务，小写英文、连字符分词。 | `eth-weak-labels` |
| `.ipynb` | Standard Jupyter notebook extension. / Jupyter 标准扩展名。 | `.ipynb` |

Example: `0401_starlink-uplink_feature_eth-weak-labels.ipynb` means chapter 04, generation 01; the next distinct generation of this work would be `0402_starlink-uplink_feature_eth-weak-labels.ipynb`. The version resets to `01` in a new chapter. / 例如 `0401` 表示第 04 章第 01 代，下一代为 `0402`；进入新章节时版本从 `01` 重新开始。

Use underscores only between the four fields, hyphens within a field, and ASCII lowercase letters and digits. Do not use spaces, uppercase letters, Chinese characters, `final`, `new`, `copy`, `(1)` or a redundant `v2` suffix. Each project must have unique `CCVV` IDs. / 字段间仅用下划线，字段内用连字符；每个项目的四位编号不得重复。

### Chapter and stage mapping / 章节与阶段对照

The mapping below preserves the existing Starlink project workflow order. Use it as a default for future projects; document project-specific additions before assigning them. / 下表保留当前 Starlink 项目的流程顺序，作为未来项目默认章节；如需扩展，先在对应项目 README 中登记。

| Chapter | Stage | Purpose / 用途 |
| --- | --- | --- |
| `00` | `setup` | Environment and dependency checks / 环境与依赖检查 |
| `01` | `audit` | Data inventory, provenance, quality checks / 数据审计、来源与质量检查 |
| `02` | `eda` | Exploratory data and signal analysis / 探索性数据与信号分析 |
| `03` | `prep` | Cleaning, preprocessing, splitting / 清洗、预处理与划分 |
| `04` | `feature` | Feature research, extraction and selection, weak-label feasibility / 特征研究、提取、选择与弱标签可行性 |
| `05` | `baseline` | Baseline methods and reference models / 基线方法与模型 |
| `06` | `train` | Model training and tuning / 模型训练与调参 |
| `07` | `eval` | Evaluation, validation and scoring / 模型评估、验证与评分 |
| `08` | `report` | Results, comparisons and visualisation / 结果汇总与可视化 |
| `09` | `demo` | End-to-end demonstration / 端到端演示 |
| `10` | `exp` | Other exploratory experiments / 其他探索性实验 |

### Examples / 命名示例

```text
0101_starlink-uplink_audit_data-inventory.ipynb
0201_starlink-uplink_eda_eth-capture-exploration.ipynb
0301_starlink-uplink_prep_session-split.ipynb
0401_starlink-uplink_feature_eth-weak-labels.ipynb
0402_starlink-uplink_feature_eth-weak-labels.ipynb
0501_starlink-uplink_baseline_energy-detector.ipynb
0601_starlink-uplink_train_feature-classifier.ipynb
0701_starlink-uplink_eval_lab-check.ipynb
0801_starlink-uplink_report_lab-results.ipynb

0201_mouse-dynamics_eda_trajectory-analysis.ipynb
0401_mouse-dynamics_feature_motion-features.ipynb
0601_mouse-dynamics_train_identity-verification.ipynb
```

These include illustrative future filenames; see the index below for existing notebooks. / 示例包含尚未实现的文件，实际文件以下方索引为准。

### Version control / 版本管理

- A distinct generation within a chapter increments `VV`, e.g. `0401 → 0402`. Keep the chapter and stage fixed. Retain previous generations when needed for experimental comparison or traceability; use Git history for minor corrections within a generation. / 发生实质性实验迭代时增加代数，章节及阶段不变；按需保留历史代，代内小修通过 Git 管理。
- Record the changed method, configuration, seed, dataset/split, dependencies and generation history in the notebook or linked worklog as applicable. / 按需在 Notebook 或关联日志中说明方法、配置、随机种子、数据划分、依赖及代际变更。
- Do not reuse an already assigned generation number or use `00` as a generation. If a chapter needs more than 99 generations, document a migration before changing the format. / 不重复使用已分配代数，也不使用第 00 代；若超过 99 代，先规划并记录迁移。
- Clear execution outputs before committing new experimental work; keep private raw data, private labels and completed ledgers out of Git. / 新实验提交前清除输出；私有原始数据、标签及已填台账不入 Git。
- Check the filename against this regex, then verify that chapter and stage match the table above. / 文件名先通过正则，再核对章节与阶段对应关系。

```regex
^[0-9]{2}(?:0[1-9]|[1-9][0-9])_[a-z0-9]+(?:-[a-z0-9]+)*_(setup|audit|eda|prep|feature|baseline|train|eval|report|demo|exp)_[a-z0-9]+(?:-[a-z0-9]+)*\.ipynb$
```

## Existing notebooks / 已有笔记本

| Chapter / Generation | Notebook | Purpose / 用途 |
| --- | --- | --- |
| 02 / 01 | [0201_starlink-uplink_eda_eth-capture-exploration.ipynb](0201_starlink-uplink_eda_eth-capture-exploration.ipynb) | ETH capture inventory, continuity checks and exploratory IQ visualisation / ETH 采集数据盘点、连续性检查与 IQ 探索性可视化 |
| 04 / 01 | [0401_starlink-uplink_feature_eth-weak-labels.ipynb](0401_starlink-uplink_feature_eth-weak-labels.ipynb) | Weak-label feasibility, feature-space exploration and grouped validation / 弱标签可行性、特征空间探索与分组验证 |
| 07 / 01 | [0701_starlink-uplink_eval_lab-check.ipynb](0701_starlink-uplink_eval_lab-check.ipynb) | Laboratory ledger and blind-test scoring checks / 实验台账及盲测评分检查 |

Migrated from the former three-digit numbering convention on 2026-12-31. The existing notebooks are assigned generation 01 for this migration; previous Git history is retained. / 2026-12-31 从原三位编号迁移，现有文件统一登记为各章节第 01 代，历史提交仍然保留。
