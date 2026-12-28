# Notebooks / 实验笔记本

This directory contains Jupyter/Colab notebooks for data exploration, reproducible experiments, evaluation and reporting.

Record daily notebook-related work and link to the relevant files in [daily worklogs](../docs/worklogs/README.md). / 每日 Notebook 开发进度请记录在[任务日志](../docs/worklogs/README.md)，并链接相关文件。

## Notebook naming standard / 统一命名规范

**Scope / 适用范围:** All newly created project notebooks (`.ipynb`), including research, coursework, internship and personal AI/data-science projects. Use the same convention in every future project's `notebooks/` directory.

```text
NNN_<project>_<stage>_<task>.ipynb
```

| Field | Rule / 规则 | Example |
| --- | --- | --- |
| `NNN` | Three-digit workflow/order ID; normally allocate in steps of 10 to leave room for insertion. / 三位流程编号，建议按 10 递增，方便插入。 | `010` |
| `project` | Stable short English project slug; lowercase, hyphen-separated. / 项目固定英文简称，小写、连字符分词。 | `starlink-uplink` |
| `stage` | One controlled stage code from the table below. / 使用下表中的阶段代码。 | `eda` |
| `task` | Specific notebook purpose, lowercase English words separated by hyphens. / 描述笔记本的具体任务，小写、连字符分词。 | `iq-spectrum` |
| `.ipynb` | Standard Jupyter notebook extension. / Jupyter 标准扩展名。 | `.ipynb` |

Use underscores **only** to separate the four fields, and hyphens within a field. Use ASCII lowercase letters and digits; no spaces, Chinese characters, uppercase letters or ambiguous suffixes such as `final`, `new`, `copy` and `(1)`. Within each project, keep workflow IDs unique and stable after assignment. IDs express an intended reading/execution order, not a date or version.

### Stage codes / 阶段代码

| Code | Purpose / 用途 |
| --- | --- |
| `setup` | Environment, dependencies, connectivity / 环境与依赖检查 |
| `audit` | Data inventory, provenance, quality checks / 数据审计、来源与质量检查 |
| `eda` | Exploratory data and signal analysis / 探索性数据与信号分析 |
| `prep` | Cleaning, transformation, splitting / 数据清洗、预处理与划分 |
| `feature` | Feature extraction and selection / 特征提取与选择 |
| `baseline` | Baseline methods and reference models / 基线方法与模型 |
| `train` | Model training and tuning / 模型训练与调参 |
| `eval` | Evaluation, validation and scoring / 模型评估、验证与评分 |
| `report` | Results, comparisons and figures / 结果汇总与可视化 |
| `demo` | End-to-end demonstration / 端到端演示 |
| `exp` | Exploratory research outside the standard stages / 其他探索性实验 |

### Examples / 命名示例

The following are illustrative names, not a list of implemented notebooks. / 以下为命名示例，并不代表文件已经实现。

```text
010_starlink-uplink_audit_data-inventory.ipynb
020_starlink-uplink_eda_eth-capture-exploration.ipynb
030_starlink-uplink_prep_session-split.ipynb
040_starlink-uplink_feature_spectral-features.ipynb
050_starlink-uplink_baseline_energy-detector.ipynb
060_starlink-uplink_train_feature-classifier.ipynb
070_starlink-uplink_eval_lab-check.ipynb
080_starlink-uplink_report_lab-results.ipynb

010_mouse-dynamics_eda_trajectory-analysis.ipynb
020_mouse-dynamics_feature_motion-features.ipynb
030_mouse-dynamics_train_identity-verification.ipynb
```

### Version control / 版本管理

- Keep the filename stable for revisions of the same deliverable. Use Git commits, tags and notebook changelogs for version history rather than creating `v2`, `final` or duplicate notebooks. / 同一交付物迭代时保持文件名不变，通过 Git 提交、标签或笔记本变更日志管理版本。
- Give a genuinely separate experiment a new workflow ID and a descriptive task name. Record its configuration, random seed, dataset/split and dependencies inside the notebook or associated configuration file, where applicable. / 独立实验使用新的流程编号和明确任务名；按需记录实验配置、随机种子、数据集及划分和依赖。
- Clear execution outputs before committing, consistent with this repository's root README. Do not commit private raw data, private labels or completed ledgers. / 提交前清除输出，不提交私有原始数据、标签或已填写的实验台账。
- Before adding a notebook, check its filename against this pattern. / 新建文件时检查命名是否符合以下格式：

```regex
^[0-9]{3}_[a-z0-9]+(?:-[a-z0-9]+)*_(setup|audit|eda|prep|feature|baseline|train|eval|report|demo|exp)_[a-z0-9]+(?:-[a-z0-9]+)*\.ipynb$
```

## Existing notebooks / 已有笔记本

| Notebook | Purpose / 用途 |
| --- | --- |
| [020_starlink-uplink_eda_eth-capture-exploration.ipynb](020_starlink-uplink_eda_eth-capture-exploration.ipynb) | ETH capture inventory, continuity checks and exploratory IQ visualisation / ETH 采集数据盘点、连续性检查与 IQ 探索性可视化 |
| [070_starlink-uplink_eval_lab-check.ipynb](070_starlink-uplink_eval_lab-check.ipynb) | Laboratory ledger and blind-test scoring checks / 实验台账及盲测评分检查 |

The legacy notebooks have been migrated to the naming standard; repository references and the Colab badge were updated with the filenames. / 已按统一规范迁移历史 Notebook，并同步更新仓库引用及 Colab 链接。
