# Notebooks / 实验笔记本

This directory contains Jupyter/Colab notebooks for research, reproducible experiments and evaluation. Record daily progress and link deliverables in [daily worklogs](../docs/worklogs/README.md).

本目录集中存放研究、可复现实验和评估 Notebook；每日开发进度及交付物链接记录在[任务日志](../docs/worklogs/README.md)。

## Notebook naming standard / 统一命名规范

```text
CCVV_<project>_<stage>_<task>.ipynb
```

**CCVV = chapter + generation / 章节编号 + 版本代数。** Use four contiguous digits, two per field, padded with leading zeros. All project notebooks belong in `notebooks/`.

| Field | Rule / 规则 | Example |
| --- | --- | --- |
| `CC` | Actual research chapter, starting at `01` and allocated consecutively as new research questions or deliverables are introduced. / 按实际研究进程连续分配章节编号，从 `01` 开始；出现新的研究问题或独立交付物时建立下一章。 | `02` |
| `VV` | Generation within that chapter, starting at `01` and increasing after every substantive update. / 本章版本代数，从 `01` 开始，每次重大更新递增一代。 | `01` |
| `project` | Stable project slug, lowercase English and hyphens. / 固定项目英文简称，小写、连字符分词。 | `starlink-uplink` |
| `stage` | Descriptive research activity code, independent of chapter number. / 研究活动类别代码，不与章节号固定绑定。 | `feature` |
| `task` | Stable, specific research task slug, lowercase English and hyphens. / 具体研究任务英文简称，小写、连字符分词。 | `eth-weak-labels` |

Example: `0201_starlink-uplink_feature_eth-weak-labels.ipynb` is chapter 02, first generation. A substantive revision of this same research task becomes `0202_starlink-uplink_feature_eth-weak-labels.ipynb`; the subsequent substantive revision becomes generation `03`. / 例如 `0201` 为第 02 章第 01 代；同一任务重大更新后，编号依次升级为 `0202`、`0203`。

Use underscores only between fields; use hyphens inside slugs. Do not use spaces, uppercase letters, Chinese characters or suffixes such as `final`, `new`, `copy`, `(1)` or redundant version suffixes. Each `CCVV` ID must be unique within a project. Do not use chapter or generation `00`.

### Chapter allocation / 章节分配

- Allocate chapters in actual research order: `01`, `02`, `03`, ... . Do not reserve or skip chapters simply because a conventional pipeline stage has not been implemented. / 章节依实际工作开展顺序连续分配；不因某个标准流程阶段尚未实施而预留、跳号。
- A new independent research question or deliverable receives the next unused chapter number and generation `01`. An update pursuing the same research question remains in its existing chapter. / 新研究问题或独立交付物使用下一个未使用章节号，版本重新从 `01` 开始；同一问题下的迭代仍归原章节。
- Keep the assigned chapter stable after registration; adding future work does not renumber existing chapters. Document any exceptional migration and update every reference in the same commit. / 登记后章节编号保持稳定；新增工作不重排历史章节。特殊迁移应记录原因并在同一提交中更新全部引用。

### Stage vocabulary / 研究活动类别

The following codes describe what a notebook does; they do not determine its chapter number. Multiple chapters may have the same stage code. / 以下代码仅描述工作性质，不决定章节编号；不同章节可使用同一类别。

| Stage | Purpose / 用途 |
| --- | --- |
| `setup` | Environment and dependency checks / 环境与依赖检查 |
| `audit` | Data inventory, provenance and quality checks / 数据审计、来源与质量检查 |
| `eda` | Exploratory data and signal analysis / 探索性数据与信号分析 |
| `prep` | Cleaning, preprocessing and splitting / 清洗、预处理与划分 |
| `feature` | Feature research, extraction, selection and weak-label feasibility / 特征研究、提取、选择与弱标签可行性 |
| `baseline` | Baseline and reference methods / 基线方法与模型 |
| `train` | Model training and tuning / 模型训练与调参 |
| `eval` | Evaluation, validation and scoring / 模型评估、验证与评分 |
| `report` | Results, comparisons and visualisation / 结果汇总与可视化 |
| `demo` | End-to-end demonstration / 端到端演示 |
| `exp` | Other exploratory experiments / 其他探索性实验 |

### When to increase a generation / 何时升级版本

Increase `VV` by one whenever a major change alters the research method, evidence, experiment design, reproducibility or interpretation. Examples include:

| Major update → next generation / 重大更新 → 升代 | Minor correction → same generation / 小修 → 保持代数 |
| --- | --- |
| New data source, label strategy, grouping or split protocol / 新数据源、标签策略、分组或数据划分协议 | Spelling, comments or formatting / 拼写、注释或排版 |
| New or substantially changed feature extraction, model, baseline or evaluation method / 新增或实质修改特征提取、模型、基线、评估方法 | Link or filename correction, without changing research / 不改变研究内容的链接或命名修正 |
| Major experimental redesign, new substantial evidence or materially changed conclusions / 重大实验重设计、新的重要证据或实质改变的结论 | Minor bug fix that does not change results, interpretation or validity / 不改变结果、解释及有效性的微小修正 |

On a generation upgrade, rename the current notebook with the new generation number, update the index, Colab badges, Markdown links, source/test paths and relevant worklog references in the same commit. Git history preserves the previous generation; retain a separate older-generation notebook only when explicitly needed for comparison, and label/index it accordingly. Record what changed, why, validation results and limitations. / 升代时直接更新当前 Notebook 文件名；同一次提交中更新目录索引、Colab 徽标、Markdown 链接、源代码及测试路径、关联工作日志。默认通过 Git 保留历史代，仅在确有实验比较需要时独立保留旧代并明确登记。记录变更内容、原因、验证结果及局限。

Do not increment a generation merely for naming migrations, documentation maintenance or small fixes. Do not reuse an assigned generation number; document a migration before exceeding 99 chapters or generations. Clear execution outputs before committing new experimental work; do not commit private raw data, labels or completed ledgers.

单纯更名、文档维护或小修不升代；不得重复使用已分配代数。若章节或代数超过 99，先规划迁移。新实验提交前清除输出；不提交私有原始数据、真值标签或完整评估台账。

### Validation / 命名及引用检查

```regex
^(?:0[1-9]|[1-9][0-9])(?:0[1-9]|[1-9][0-9])_[a-z0-9]+(?:-[a-z0-9]+)*_(setup|audit|eda|prep|feature|baseline|train|eval|report|demo|exp)_[a-z0-9]+(?:-[a-z0-9]+)*\.ipynb$
```

Verify consecutive registered chapters, unique IDs, valid filenames and all cross-references before committing. / 提交前核验章节连续性、编号唯一性、文件名及跨文件引用；确认不再引用被替换的文件名。

## Current research chapter index / 当前研究章节索引

| Chapter / generation | Notebook | Purpose / 用途 |
| --- | --- | --- |
| 01 / 01 | [0101_starlink-uplink_eda_eth-capture-exploration.ipynb](0101_starlink-uplink_eda_eth-capture-exploration.ipynb) | ETH capture inventory, continuity checks and exploratory IQ visualisation / ETH 采集数据盘点、连续性检查与 IQ 探索性可视化 |
| 02 / 01 | [0201_starlink-uplink_feature_eth-weak-labels.ipynb](0201_starlink-uplink_feature_eth-weak-labels.ipynb) | Weak-label feasibility, feature-space exploration and grouped validation / 弱标签可行性、特征空间探索与分组验证 |
| 03 / 01 | [0301_starlink-uplink_eval_lab-check.ipynb](0301_starlink-uplink_eval_lab-check.ipynb) | Laboratory ledger and blind-test scoring checks / 实验台账及盲测评分检查 |

The current chapter index follows the agreed research workflow. The next new independent research chapter is 04; a major update to an existing chapter only increments its generation. This naming migration does not constitute a new experimental generation. / 章节索引遵循已确认的实际研究进程；下一独立章节为 04，现有章节重大更新仅递增该章代数。本次命名迁移不构成新的实验代。
