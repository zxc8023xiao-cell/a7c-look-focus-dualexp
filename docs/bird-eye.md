# BirdEye — A7C 鸟眼模型选择模组

> 仅适用于 **Sony ILCE-7C（α7C）/ 固件 2.00**，依赖已安装的 **MLV2 / `a7c_boot` SD 模组底座**。这是非官方研究项目，不是 Sony 功能。

**BirdEye.mod**（SMOD v2，无 hook，开机自动启用）在 `MENU → Mods → 鸟眼模型 → 识别模型` 中提供模型切换。**v0.15.0 起精简为 3 项，只保留实机用过的最稳两档权重 + 原厂：**

```text
鸟眼模型
  识别模型    v4优先级（默认） | C1基础 | 原厂动物
```

- `v4优先级`（默认）：低背景误报档；眼窗是唯一正类，头/身/背景无眼窗口都当难负例压制。用户实机测试 v3→v4 后确认“眼睛识别更准”，但反馈“眼睛和背景识别比较多，其它部位很少”，因此做过 v5 分级兜底实验。
- `v5分级兜底` 已实测**背景明显多了**（纯背景窗 ≥Tlow eBird val 13.1%→20.4%），**v0.15.0 已退出菜单，文件也不再随 release 分发**；同样退出的还有 v1/v2/v3 历史实验权重（git tag `v0.14.1` 及更早可查）。
- `C1基础`：最早的 A7C 可移植基础模型（A7R3A C1 移植到 A7C 布局）。
- `原厂动物`：解除 RAM 覆盖，露出相机 ROM 里的原厂 `sa_aed.bin`。

**重启后不记忆选择，回默认 `v4优先级`。** 选择 `原厂动物` 会恢复原厂权重与菜单文字「动物」；鸟眼模型下菜单「拍摄主体检测 → 动物」会显示为「鸟类」。

## 安装

1. 把 [`mods/BirdEye.mod`](../mods/BirdEye.mod) 复制到 `SD:/mods/`。
2. 把 `models/` 中两个文件复制到 `SD:/BirdEye/`，文件名保持：`v4.bin`、`c1.bin`。
3. 插卡开机（首次加载稍慢）→ `MENU → Mods → 鸟眼模型 → 识别模型` 左右切模型。
4. 不再需要的旧文件 `BirdEye/v1.bin`、`v2.bin`、`v3.bin`、`v5.bin`、`factory.bin` 可删（mod 不读；删错也不影响开机回原厂）。

`BirdEye.mod` 只选择/装载模型（约 3.4 KB，不内嵌 1MB 权重）；不改变 FocusBracket / DblExp，也没有 SMOD hook 记录，可同卡共存。它通过 Sony `Fsys_Open/Read/Close` 读 `B:/BirdEye/*.bin`，写入 `/tmp_bt/birdmnt/sa_aed.bin`（tmpfs），再 bind mount 到 `/usr/sabin/sa_aed.bin`。**不写 Flash**；重启 RAM 覆盖消失。

若 mod 未出现在 Mods 列表：确认 `SD:/mods/BirdEye.mod`、底座能加载其它 mod；删卡/拔电池回原厂。日志 `/setting/zvc/zvc-mod.log` 的 `bird-*` 行可诊断：`bird-on-sel`（应 0=v4）、`bird-openrc`、`bird-readtotal 1075588`、`bird-bindmount 0`、`bird-label 1`。

## 文件与哈希

| 文件 | 菜单名 | SHA-256 |
|---|---|---|
| `models/v4.bin`（1,075,588 B） | v4优先级（默认） | `ab06ce0d6036ce36c437efae686004a0fd5a7e585f1914c03befaedbd8f69182` |
| `models/c1.bin`（1,075,588 B） | C1基础 | `f4f3729277c629828bb96592587fb50a31af59ef7bdc760c9e16591f4d1b6a21` |
| `mods/BirdEye.mod`（3,420 B） | — | `244e8d2b514f473a839838ba56a66b366cacb81bf77353577932846cb1882d99` |

全部是同一套 **A7C SA-AED `0x0E` / Stage74 95-op int16** 结构，单 `score` + P1/P2 眼点 + P3 喙点；不是新分类器，只是权重不同。v4 的 `MD5 07cbfe6dffc60b8375e81b0c4847f7c2`、SUM32 `0x8f278a95`。

## v4 的离线指标（公开数据，非相机实测）

误差单位：Stage74 输出网格像素（64 格=ROI 边长）。每图 2 个固定模拟 ROI。

| 模型 | CUB test mean / hit@3 | BirdGaze eBird val mean / hit@3 | eBird test mean / hit@3 |
|---|---:|---:|---:|
| C1基础 | 3.362 / 62.0% | 10.43 / 11.9% | 10.68 / 10.1% |
| v3（历史） | 3.120 / 65.2% | 7.71 / 23.5% | 8.12 / 20.3% |
| **v4优先级（默认）** | **2.997 / 67.7%** | **7.30 / 28.0%** | **7.77 / 21.9%** |

- v4 的 hit@5：CUB 84.5%、eBird val 45.6%、eBird test 40.2%。
- v4 eBird val 眼窗 ≥Tlow 75.0% / ≥Thigh 52.3%；CUB test 随机非眼窗 ≥Tlow 7.45%（v3 7.95%、C1 12.05%），喙/脸硬负 5.65%（v3 6.50%）。
- 优先级留出（每图眼窗最高分 vs 头/身/背景无眼窗口最高分；pick=最高分且≥Tlow）：eBird val 头/身/背景窗 ≥Tlow 4.7/4.3/3.4%（v3 15.4/11.7/9.7）；整图有非眼窗 ≥Tlow 38.5%（v3 69.2%）；eyeWins 76.5%（v3 68.5%）；safeLock 33.5%（v3 15.0%）；CUB test safeLock 73.4%。
- v4 训练：从 v3 出发的优先级加权续训（`public_v5_prio`→`public_v8_prio` ep02，RTX 3080 GPU，CUDA torch 2.14.1+cu130）；头/身/背景分层无眼负例（14,944 / 46,825 / 19,539 窗）权重 1.25/0.9/0.55，眼正窗 1.2。无相机私拍、无 HRNet 软标签。

## v5 分级兜底为什么退出（历史）

v4 后用户反馈“眼睛和背景识别比较多，其它部位很少”，试过把同一个 score 改成 **眼1.0 > 头0.62 > 身0.55 > 背景0** 的 graded 目标（v5，`public_v11_graded`）。公开留出确实：eBird val 眼≥Tlow 80.8%、头≥Tlow 46.9%、身≥Tlow 28.1%、眼未达Tlow时52%可由头/身兜底；但纯背景窗≥Tlow 从 v4 13.1% 升到 20.4%（eBird test 11.9→24.3%）。v0.14.0 设为默认后用户实机反馈“**v5背景明显多了**”→ v0.14.1 默认改回 v4，v0.15.0 彻底退出菜单。
后续试过 COCO val2017 非鸟纯背景负例（v13 vs对照 v14）：眼/头/身/兜底更高但 eBird val 纯背景窗≥Tlow 33.8% vs 19.6%，未采用。也试过只训 score 头（101 参数）+ v4 高分训练负例过采样（v15–v17）：v15 pos1.2 把 eBird val 整图非眼≥Tlow 38.5→30.8% 但眼≥Tlow 75.0→71.2%、≥Thigh 52.3→48.5%；pos1.5 基本与 v4 持平；pos2.0 抬到眼≥Tlow 78.5% 但非眼≥Tlow 46.9%。没有同时不丢眼召回的版本 → **保持 v4 不变**。详见工作区报告。

## 来源 / Attribution

本项目是公开研究之上的**修改衍生作品**：

- **BirdEye 移植与训练**：`zxc8023xiao-cell`（本仓库）。v1/v2/v3 在 CPU 上对 C1 继续微调；v4 为 v3 的优先级加权续训（RTX 3080 GPU，CUDA torch）；v5/v6 为已退出/未发布实验。`models/*.bin` 均为 **modified versions**。
- **初始 C1 权重与 A7C 移植基础**：**[3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye)** — Sony A7R3A Stage74 鸟眼重训、C1 权重、坐标约定、真机验证。© 2026 3D6P-awa（A7R3A Research Contributors），**A7R3A Research Non-Commercial License v1.0**（见 `LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`）。
- **BirdGaze_v2**：[Tomas-Fitas-Santos/Bird_HKE](https://github.com/Tomas-Fitas-Santos/Bird_HKE)，DOI [10.5281/zenodo.20241043](https://doi.org/10.5281/zenodo.20241043)。仅用 corrected subset 中 eBird 图/标注（crown/left eye/right eye/beak tip），学术非商业；本仓库不重新分发。
- **CUB-200-2011**：[Caltech-UCSD Birds 200-2011](https://www.vision.caltech.edu/datasets/cub_200_2011/)，Wah et al.，DOI [10.22002/D1.20098](https://doi.org/10.22002/D1.20098)。使用 eye part locations（及头部/身体部位做难负例）；仅非商业研究/教育，不重分发。
- **方法参考（不含其资产）**：难度负例/置信度校准/降质蒸馏思路参考尼康 EXPEED7 社区公开文档 [YCX81/expeed7-models](https://github.com/YCX81/expeed7-models)、[ye602a/FurryKON](https://github.com/ye602a/FurryKON)。未使用其权重/代码，也未用其私有人工数据（COCO val2017 仅作过本地未发布实验）。
- **Sony / 原厂权重**：ILCE-7C FW2.00、SA-AED 0x0E、原厂 `sa_aed.bin` 归 Sony 所有；本仓库不分发原厂固件/文件；「原厂动物」仅运行时解除 RAM 覆盖。
- **模组框架**：MLV2 / `a7c_boot` / `sony-a7c-open-plugin`（waisiwei 等）；**UXC 字符串表**参考 [qn06142/zv-e10-re](https://github.com/qn06142/zv-e10-re)。

### 训练/评测数据用量（摘要）

CUB 官方 train 5,813 可用眼点组；test 5,616 图 / 11,716 眼点。BirdGaze_v2 eBird：train 2,579 图；val 260 图 / 1,039 眼点；test 395 图 / 1,580 眼点（仅评测）。v4 用这些公开数据 + 从 train 构造的解剖负例；无相机私拍。已退出实验用过的 COCO val2017 非鸟图仅本地研究、不随仓库分发。

## 许可与限制

- 代码/文档：根 [LICENSE](../LICENSE)（MIT）。**`models/*.bin` 权重是上游 C1 的修改衍生作品，适用《A7R3A 研究非商业许可 v1.0》**：仅个人学习、非商业研究、非营利教学；未经许可不得商用、倒卖、转售、付费再分发；再分发须附许可、署名、来源链接并标明已修改。
- v4/C1 仍是研究候选：64×64 小窗/偏心、追焦移动、OOB 边缘、羽毛/文字假阳、ROI 覆盖等问题未彻底解决。**v4 是目前实机用过的最稳档**（用户反馈：v3 比之前准；v4 头/身识别少、背景仍会有；v5 背景明显更多已回退）。无量化相机 A/B，不保证实机表现。
- 改机有风险：异常时断电/拔电池并移除 `SD:/mods/BirdEye.mod` 回原厂。不提供担保。
