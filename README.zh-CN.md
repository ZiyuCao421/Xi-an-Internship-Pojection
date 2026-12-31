# Starlink 上行信号检测实验

该项目用于储存、分析、撰写相关项目的报告。

[English](README.md) · [数据审核](docs/data-audit.md) · [实验协议](docs/lab-protocol.md) · [验收 Notebook](notebooks/0701_starlink-uplink_eval_lab-check.ipynb)

同一套实验室设备重新采集一批信号后，模型能否区分 Starlink 上行信号与功率相近的其他真实信号？

每次输入一段匿名、离线的 IQ 数据，输出 **YES / NO**，表示片段中是否存在目标信号。首阶段固定实验室设备和采集条件。

> **当前进度**　已整理数据清单、分组检查脚本和盲测计分工具。能量基线与分类模型待开发，尚无实测识别率。实验范围不含跨地点、跨设备或现场部署性能。

## 数据是否够用

[ETH Zürich 公开目录](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/)中共有 43 份采集记录，其中 24 份声明包含原始 IQ，有效采样时长合计 **200.05 秒**。43 份记录均标记为 `is_idle=false`，该字段无法给每个切片标注真实类别。

现有数据可用于开发读取程序和探索信号特征。已核实材料中，能直接作为独立三态盲测的完整轮数为 **0**。第一项任务是核对同步真值凭证，并补齐缺失对照。

| 状态 | 需要独立确认的事实 | 正确输出 |
| --- | --- | --- |
| T · 目标 | 该片段内确有目标上行发射 | YES |
| B · 背景 | 正在连续录制，目标与指定对照均缺席 | NO |
| C · 真实对照 | 目标缺席，存在功率与目标有重叠的真实非目标信号 | NO |

只依靠强弱判断的模型可能通过 T 和 B，却在 C 上误报。三项全部答对才记一轮成功。如果要验证两种信号同时出现的情况，须在采集前加入第四态 M。

## 快速开始

无需先下载大型原始文件。测试环境为 Python 3.12 和 SciPy 1.17.0。在仓库根目录、已激活的虚拟环境中运行以下命令。

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

- **核对元数据或评估盲测结果**。在 Colab 或 Jupyter 打开 [验收 Notebook](notebooks/0701_starlink-uplink_eval_lab-check.ipynb)。默认运行会生成空白台账，并显示统计设计计算。评测人审核真值与独立性前，保持 `AUDIT_OK = False`。
- **检查数据泄漏**。按[数据清单说明](data/README.md)准备本地文件，运行 `python scripts/check_splits.py data/private/manifest.csv`。脚本只检查编号冲突，仍需人工核实记录是否真正独立。

## 实验顺序

1. 与实验室确认片段长度、可同步的真值来源及一种可比的真实非目标信号。建议先做 6 轮开发演练，全部排除在盲测之外。
2. 在切片和增强之前按原始录制来源分组，同源片段保持同组。排除采集间隙，不把频移后的目标信号当成负样本。
3. 先用相同片段建立能量检测基线。取得可靠对照后，再比较人工特征模型和轻量 CNN。只用开发数据拟合预处理参数和阈值。
4. 锁定候选模型、基线和协议。开发者接触匿名输入，评测者保管真值与盲测台账。

**待确认的验收标准**　目标为整轮成功率的单侧置信下限达到 90%，两次检查的整体覆盖率至少 95%。第 36 轮累计全对即可通过，失败至少 5 轮则停止。失败 1 至 4 轮时保留原结果并补至 100 轮，最终最多允许 4 轮失败。详见[统计假设及停止规则](docs/lab-protocol.md#statistical-decision)。

## 目录导航

### 文件夹职责

| 文件夹 | 应存放的文件内容 | 当前内容或状态 |
| --- | --- | --- |
| [configs/](configs/) | 经确认的非敏感实验配置，如判定时长、模型版本、统计方案 | [配置说明](configs/README.md)；具体参数待确认 |
| [data/](data/) | 本地数据目录布局、来源记录字段、数据清单格式及访问说明 | [数据说明](data/README.md)；原始 IQ、私有清单和真值标签不提交 Git |
| [docs/](docs/) | 研究技术文档、证据审查、稳定的实验设计与协议 | [数据审计](docs/data-audit.md)、[实验协议](docs/lab-protocol.md)及任务日志 |
| [docs/worklogs/](docs/worklogs/) | 每日研究与开发记录、决策、验证证据、阻塞问题和下一步计划 | [日志规范](docs/worklogs/README.md)、[每日模板](docs/worklogs/TEMPLATE.md)、[2026-12-28 工作日志](docs/worklogs/2026-12-28.md)；日志按 `YYYY-MM-DD.md` 命名 |
| [notebooks/](notebooks/) | Jupyter/Colab 探索性分析、实验与评估笔记本 | [命名规范](notebooks/README.md)、[ETH 采集数据探索](notebooks/0201_starlink-uplink_eda_eth-capture-exploration.ipynb)、[弱标签可行性](notebooks/0401_starlink-uplink_feature_eth-weak-labels.ipynb)、[实验室评估](notebooks/0701_starlink-uplink_eval_lab-check.ipynb) |
| [reports/](reports/) | 经审核、可共享的研究成果、汇总图表、性能指标、失败轮数与结论边界 | [报告说明](reports/README.md)；尚无实测分类结果 |
| [scripts/](scripts/) | 可独立运行的命令行工具，用于重复执行数据与项目检查 | [开发集划分检查脚本](scripts/check_splits.py) |
| [src/](src/) | 可复用、模块化的 Python 源代码，与探索性 Notebook 分开管理 | 已建立 `starlink_lab/` 模块结构；信号处理和模型仍待实现 |
| [tests/](tests/) | 使用模拟数据的自动化单元测试和回归测试 | [实验评估测试](tests/test_lab_check.py)、[数据划分测试](tests/test_splits.py) |

### 源代码模块职责

以下 [src/starlink_lab/](src/starlink_lab/) 子目录目前已建立职责说明，具体实现仍属于后续开发计划。

| 模块 | 应存放的代码 |
| --- | --- |
| [io/](src/starlink_lab/io/README.md) | 采集元数据及 IQ 解析、有效采集段内的限内存分块读取 |
| [preprocessing/](src/starlink_lab/preprocessing/README.md) | 信号质量检查、有效窗口验证、仅用开发数据拟合的预处理 |
| [baselines/](src/starlink_lab/baselines/README.md) | 能量检测器、开发集阈值拟合及其他基准方法 |
| [features/](src/starlink_lab/features/README.md) | 时域统计量、相对频谱功率及时频表征的提取 |
| [models/](src/starlink_lab/models/README.md) | 人工特征分类器、可选轻量 CNN 及模型训练代码 |
| [evaluation/](src/starlink_lab/evaluation/README.md) | 可复用的计分方法、评价指标、置信区间及配对模型比较 |

原始 IQ、真值映射、模型权重和填写后的台账保存在本地或私有环境中，不提交 Git。提交前清空 Notebook 输出。公开数据按原提供方条款获取和使用。
