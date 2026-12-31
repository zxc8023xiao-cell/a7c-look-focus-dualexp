# BirdEye — A7C 鸟眼模型选择模组

> 仅适用于 **Sony ILCE-7C（α7C）/ 固件 2.00**，依赖已安装的 **MLV2 / `a7c_boot` SD 模组底座**。这是非官方研究项目，不是 Sony 功能。

**BirdEye.mod**（SMOD v2，无 hook，开机自动启用）在 `MENU → Mods → 鸟眼模型 → 识别模型` 中提供模型切换：

```text
鸟眼模型
  识别模型    v5分级兜底 | v4优先级（默认） | v3公开蒸馏 | v2公开蒸馏 | C1旧版 | 原厂动物
```

**默认 `v4优先级`**（v0.14.1 起；v0.14.0 曾默认 `v5分级兜底`，但实机反馈“v5 背景明显多了”后改回）。`v5分级兜底` 是可选的兜底档：眼找不到时会让**头/身体**窗口以较低分作为次级落点；`v4优先级` 是低背景误报档（眼唯一正类、压低其它部位）。两个版本都仍可选（旧的 v3/v2/C1 也在）。v1 实验版已退出菜单（文件保留在 `models/`，历史对照用）。切换后由 mod 把所选模型装载到相机 RAM；选择「原厂动物」会解除覆盖、回到相机 ROM 里的原厂 `sa_aed.bin`。**重启后选项目标回到默认 v4，不记忆上次选择**（后续可扩展）。

## 安装

1. 把 [`mods/BirdEye.mod`](../mods/BirdEye.mod) 复制到 `SD:/mods/`。
2. 把 `models/` 中五个文件复制到 `SD:/BirdEye/`，文件名必须保持：
   - `v5.bin`、`v4.bin`、`v3.bin`、`v2.bin`、`c1.bin`（旧 `v1.bin` 不在菜单，可留可删）
3. 插卡开机（首次加载模组会稍慢），`MENU → Mods → 鸟眼模型`。
4. 进入子菜单后选 `识别模型`，左右切模型。鸟眼模型下菜单的「拍摄主体检测 → 动物」会显示为「鸟类」；回「原厂动物」会恢复「动物」。

`BirdEye.mod` 只负责选择/装载模型；不改变现有 FocusBracket / DblExp 等模组，也没有 `SMOD` hook 记录，可同卡共存。需要 `SD:/BirdEye/` 五个模型文件，是因为 mod 本体上限约 512 KB，而每个权重 1,075,588 B。它通过 Sony `Fsys_Open/Read/Close` 读 `B:/BirdEye/*.bin`，写入 `/tmp_bt/birdmnt/sa_aed.bin`（tmpfs），再 bind mount 到 `/usr/sabin/sa_aed.bin`。**mod 不写 Flash**；开机的 RAM 覆盖仅在选择/开 ON 时生效。

若 mod 未出现在 Mods 列表：确认根目录是 `mods/`（小写）、文件名是 `BirdEye.mod`、底座已安装并能加载其它 mod；删卡/拔电池可回到原厂状态。查看 `/setting/zvc/zvc-mod.log` 中的 `bird-*` 行可诊断（`bird-on-sel`、`bird-openrc`、`bird-readtotal`、`bird-bindmount`、`bird-memwrite` 等）。

## 模型

全部模型是同一套 **A7C SA-AED `0x0E` / Stage74 95-op int16** 结构，文件大小均为 1,075,588 B。模型不是新分类器：它们仍只是“动物眼/鸟眼”关键点网络，只是权重训练版本不同。

| 文件 | 菜单名 | 定位 | SHA-256 |
|---|---|---|---|
| `models/v5.bin` | v5分级兜底（v0.14.0 默认；v0.14.1 起可选） | v4 续训的**分级 priority score**：眼 1.0 > 头 0.62 > 身 0.55 > 背景 0；眼找不到时头/身作次级落点；定位/眼召回均优于 v4 | `f3f4ac79c5789d373092182ec62ca2f238f224c154a52f16b4add667d62dca30` |
| `models/v4.bin` | v4优先级（默认） | v3 续训的**优先级加权**版：眼是唯一正类，头/身/背景当难负例压制（v0.13.0 默认）；eBird 眼分数偏保守 | `ab06ce0d6036ce36c437efae686004a0fd5a7e585f1914c03befaedbd8f69182` |
| `models/v3.bin` | v3公开蒸馏 | 公开数据微调 v3 ep02（v0.12.0 默认） | `3705d498ba5bb35f71545df45b790c4036ef67dac1486f780d1a09694d48d789` |
| `models/v2.bin` | v2公开蒸馏 | 公开数据微调 v2 ep04，接近 v3 | `66f929739b97d6c7098da4be594d23ae59aa8949364cdf1565e493acbeb9ded8` |
| `models/c1.bin` | C1旧版 | 旧 C1 移植（A7R3A C1 → A7C 0x0E） | `f4f3729277c629828bb96592587fb50a31af59ef7bdc760c9e16591f4d1b6a21` |
| `models/v1.bin` | （不在菜单） | 旧实验版；负例过自信，保留仅历史对照 | `17296290f48ec68170be9c09410afc6e4d4e864b50f715caa45cff8a7d51f1ac` |

`BirdEye.mod` SHA-256：`567cc67e804408a9c4515e0d70d638fd748288aef121974a7628105d2e4555bc`（3,516 B；v0.14.1 菜单 6 项：v5分级兜底 / **v4优先级默认** / v3公开蒸馏 / v2公开蒸馏 / C1旧版 / 原厂动物；v1实验退出菜单）。「原厂动物」不需要/不包含原厂文件：它只解除 RAM 覆盖，露出相机自己 ROM 中的原厂 `sa_aed.bin`。

### 公开数据实测误差

误差单位为 Stage74 输出网格像素（64 格对应 ROI 边长；乘 ROI 边长/64 得原图像素）。每个留出图 2 个固定模拟 ROI；不是 A7C 相机实测。

| 模型 | CUB test mean | CUB hit@3 | BirdGaze eBird val mean | eBird val hit@3 | eBird test mean | eBird test hit@3 |
|---|---:|---:|---:|---:|---:|---:|
| C1 | 3.362 | 62.0% | 10.43 | 11.9% | 10.68 | 10.1% |
| v2 ep04 | 3.137 | 65.0% | 7.70 | 23.4% | 8.16 | 19.9% |
| v3 ep02 | 3.120 | 65.2% | 7.71 | 23.5% | 8.12 | 20.3% |
| v4 优先级 | 2.997 | 67.7% | 7.30 | 28.0% | 7.77 | 21.9% |
| **v5 分级兜底（推荐）** | **2.914** | **68.9%** | **7.03** | **31.4%** | **7.59** | **24.7%** |

v5 的 hit@5：CUB test 85.2%，eBird val 47.4%，eBird test 42.2%。v5 眼窗 ≥Tlow / ≥Thigh：CUB test 96.2%/87.4%，eBird val 71.3%/42.5%，eBird test 72.8%/40.9%（比 v4 高，不再是“更保守”的取舍）。

> ⚠️ v4 的“常规负例”指标（随机非眼/喙脸硬负）在 v5 上不再适用：v5 是分级目标，头部/喙脸/身体窗口被**有意**赋予 0.62/0.55 的目标分。纯背景（鸟框外）误报升高则是真实代价，见下节。

v4 在 CUB test 的 hit@5 为 84.5%（v3 83.7%），eBird val 45.6%（43.1%），eBird test 40.2%（37.0%）。v4 的代价是眼分数更保守：eBird val 眼窗 ≥Thigh 的比例 v3 42.1% → v4 37.9%，≥Tlow v3 67.9% → v4 62.5%。v3 在 CUB test 随机非眼负样本上 ≥Tlow（0.4928）为 7.95%（C1 12.05%），喙/脸硬负例 6.50%（C1 8.30%）；v4 为 7.45% / 5.65% / 随机训练负例 7.00%。用户曾在上机对比后反馈 v3「比之前准了」；v4/v5 尚无实机数据。上述为公开数据离线指标，不构成对相机 AF 表现的保证。

### 优先级加权 v4（“眼 > 头 > 身 > 背景”）

用户上机反馈 v3 仍会把对焦框带到眼睛以外的地方。用公开留出集做了分层诊断：

- 用 CUB test `part_locs`（14 个可见部位）与 eBird val/test 的 crown/beak-tip/bbox 几何构造**无可见眼**的三类窗口：头区（喙/冠/额/枕/喉）、身区（背/腹/胸/翅/腿/尾）、鸟框外背景；eBird val 每类 1,281 / 1,518 / 1,031 窗。v3 在 eBird val 上，头区窗 ≥Tlow 15.4%、身区 11.7%、背景 9.7%；69.2% 的鸟图里至少有一个非眼窗口达到 Tlow，而“眼窗 ≥Thigh 且所有非眼窗 <Tlow”的稳健锁定图只占 15.0%。
- 因此 v4 把眼窗当作唯一正类，按“离眼越近越难”的优先级加权：眼正窗 1.2、头区负例 1.25（最高权重的难负例）、身区 0.9、背景 0.55；旧随机非眼 0.8、旧喙/脸硬负 1.0。训练集新增 14,944 个头区窗 / 46,825 个身区窗 / 19,539 个背景窗（全部来自公开训练集；eBird 的身区/背景是几何近似，不是人工部位标注）；数据增广时强制结构化负例仍不含任何可见眼。
- 从 v3 的公开权重出发，在 RTX 3080 上做 GPU QAT 续训（`runs/public_v5_prio` → `runs/public_v8_prio`，最终选 `public_v8_prio/weights_ep02`），眼/喙坐标损失与旧 score BCE 形式不变，额外加入上述分层负例与权重。未使用相机私拍图、未使用 HRNet 软标签。

| 优先级留出指标（仅公开数据） | v3 ep02 | v4 优先级 |
|---|---:|---:|
| eBird val 头区 / 身区 / 背景窗 ≥Tlow | 15.4% / 11.7% / 9.7% | 4.7% / 4.3% / 3.4% |
| eBird test 头区 / 身区 / 背景窗 ≥Tlow | 14.2% / 15.9% / 12.2% | 5.2% / 5.2% / 3.3% |
| CUB test 头区 / 身区 / 背景窗 ≥Tlow | 12.8% / 14.7% / 7.1% | 13.9% / 14.4% / 5.9% |
| eBird val 整图非眼窗最高分 ≥Tlow | 69.2% | 38.5% |
| eBird val eyeWins（眼窗最高分 > 所有非眼窗） | 68.5% | 76.5% |
| eBird val safeLock（眼 ≥Thigh 且所有非眼 <Tlow） | 15.0% | 33.5% |
| eBird test 整图非眼窗最高分 ≥Tlow / eyeWins / safeLock | 73.2% / 72.2% / 15.2% | 35.9% / 76.5% / 33.4% |
| CUB test 整图非眼窗最高分 ≥Tlow / eyeWins / safeLock | 20.8% / 97.0% / 71.1% | 19.3% / 97.1% / 73.4% |

解读：v4 显著压低了 eBird 域的头部/身体/背景窗口误报并提高了“眼窗胜过其它窗口”的比例；但**尚未解决所有问题**：eBird val 仍有 38.5% 的图存在非眼窗口 ≥Tlow，safeLock 仅 33.5%，而且眼窗绝对分数比 v3 保守。CUB 测试集的头/身区误报仍约 14%，与 v3 相当。以上是公开数据离线指标，**不是 A7C 相机实测**；v4 尚未上机，不保证实机 AF 行为。优先级排序指模型分数排序与训练权重，不是新增了“头/身”检测头，也没有修改相机的阈值/判定逻辑。

### v5 分级兜底（v0.14.0 默认 → v0.14.1 起可选，“眼 > 头 > 身 > 背景”）

> **实机反馈（v0.14.1）**：v0.14.0 以 v5 为默认时用户反馈“v5 背景明显多了”。这与离线代价一致（纯背景窗 ≥Tlow：v4 13.1% → v5 20.4%）。v0.14.1 默认改回 **v4优先级**，v5 仍留在菜单可选。

用户在 v4 上机后反馈“还是眼睛和背景识别比较多，其它部位很少”。v4 把头/身当负类，所以它们被压低是设计使然；v5 改成**同一个 score 上的分级 priority**（不改结构、不加检测头）：

| 窗口 | v4 的目标 | **v5 的 score 目标** |
|---|---:|---:|
| 含可见眼的眼窗 | 1.0 | **1.0** |
| 头区-only（无可见眼） | 0（当负例压制） | **0.62**（> Tlow 0.4928，< Thigh 0.8） |
| 身体-only（无眼无头） | 0 | **0.55**（刚过 Tlow，最弱落点） |
| 鸟框外背景 | 0 | **0.0** |

相机阈值逻辑不变：眼窗≥Tlow 时一般分数最高；眼找不到（<Tlow）时，头/身窗因 ≥Tlow 可被接受为次级落点；背景目标 0 不应被接受。预测坐标仍沿用眼点输出；抽查 eBird val 头/身窗，预测点距 ROI 中心平均 0.15/0.18 边、100%/98% 都在窗口内，没有乱飞。

训练过程（只公开数据，RTX 3080 GPU，CUDA torch 2.14.1+cu130；参考了尼康 EXPEED7 社区“按类置信度校准 + 困难负例”的公开方法，不含他们的权重/代码）：

- 初版（`public_v9_graded`，4 epoch）：只在结构化头/身/背景负例上改分级目标，背景权重偏低 → 背景平均分 0.7、≥Tlow 约 85–88%，背景劫持严重，**已否决**。
- `public_v10_graded`（v4 → 8 epoch，lr 2.5e-5）：把旧 `neg_off`/`neg_hard` 也按可见部位重新分成头 8,616 / 身 2,234 / 背景 5,556 窗（`neg_legacy_graded_train.json`）；每 epoch 16,000 样本，头/身/背景采样 5,000/5,000/6,000，样本权重 眼正1.2 / 头1.0 / 身0.8 / 背景1.1。头/身上来了，但背景仍偏高。
- **`public_v11_graded`（v10 ep06 → 4 epoch，lr 1.5e-5，选定 ep04）**：进一步加大背景：每 epoch 背景采样 12,000（池 25,094），背景 BCE 权重 1.6；仍用眼1.0/头0.62/身0.55/背景0 目标与增广眼保护。`v12`（再续 4 epoch，lr 1e-5）召回更高一点但眼被头/身反超、背景误报也略高，未采用（留在工作区）。
- 仍是公开数据：CUB train `part_locs` + eBird train crown/beak-tip/bbox 几何；未用相机私拍图。

v5 与 v4 的优先级留出对比（`eval_graded.py`；每张图：2 个固定眼窗最高分 vs 头/身/背景留出窗最高分；pick = 最高分且 ≥Tlow 的类）：

| 留出集 / 指标 | v4 优先级 | **v5 分级兜底** |
|---|---:|---:|
| CUB test 眼窗 ≥Tlow / ≥Thigh | 96.2% / 90.9% | **98.7% / 92.8%** |
| CUB test 头区 / 身区 / 背景窗 ≥Tlow | 2.6% / 12.9% / 5.3% | **5.6% / 27.7% / 8.6%** |
| CUB test 最高分候选 = 眼/头/身/背景/无 | 95.0/0.2/1.3/0.6/2.9% | **96.9/0.3/1.5/0.5/0.8%** |
| eBird val 眼窗 ≥Tlow / ≥Thigh | 75.0% / 52.3% | **80.8% / 55.0%** |
| eBird val 头区 / 身区 / 背景窗 ≥Tlow | 18.1% / 13.1% / 13.1% | **46.9% / 28.1% / 20.4%** |
| eBird val 最高分候选 = 眼/头/身/背景/无 | 69.6/6.5/4.6/3.8/15.4% | **75.0/7.3/6.9/3.5/7.3%** |
| eBird val 眼≥Tlow 且胜出 / 眼窗未达Tlow时头或身≥Tlow | 69.6% / 32.3% | **75.0% / 52.0%** |
| eBird test 眼窗 ≥Tlow / ≥Thigh | 75.2% / 52.9% | **81.0% / 52.2%** |
| eBird test 头区 / 身区 / 背景窗 ≥Tlow | 15.9% / 15.4% / 11.9% | **43.8% / 27.1% / 24.3%** |
| eBird test 最高分候选 = 眼/头/身/背景/无 | 70.6/5.3/3.5/4.8/15.7% | **72.2/9.1/4.1/5.3/9.4%** |
| eBird test 眼≥Tlow 且胜出 / 眼窗未达Tlow时头或身≥Tlow | 70.6% / 27.6% | **72.2% / 40.0%** |

解读：

- **收益**：眼窗召回与定位继续提升（标准指标 mean/hit@3 三套全优于 v4）；头/身窗不再全被压到 0，eBird val 头窗≥Tlow 18→47%、身窗 13→28%；在 eBird val，眼窗未达 Tlow 的图中有 52% 能被头/身兜底（v4 32%）；最高分候选落在鸟体任何部位的比例 80.8→89.2%，落在背景/无 19.2→10.8%。
- **代价（必须看）**：纯背景窗 ≥Tlow 上升（eBird val 13.1→20.4%，eBird test 11.9→24.3%，CUB test 5.3→8.6%）；无鸟空帧的误触发可能比 v4 多。眼窗已达 Tlow 但有头/身分更高（被“反超”）的比例 eBird test 4.6→8.9%。这些是公开数据离线结果，**v5 尚未上机**，实机 AF 是否接受头/身兜底（以及其坐标落在头上是否符合相机预期）未验证。v1 实验版不推荐。
- 此表为 64×64 ROI 模拟打分；不是相机实测，未改 Flash、阈值或判定逻辑。

## 来源 / Attribution

本项目是建立在公开研究与公开数据之上的**修改衍生作品**，不是从零原创的模型。来源与许可如下：

- **BirdEye 移植与训练**：`zxc8023xiao-cell`（本仓库）。v1/v2/v3 是在本机 CPU 上对 C1 的 Stage74 网络继续微调得到的 **modified versions**；v4 是在 v3 上做优先级加权续训（RTX 3080 GPU，CUDA torch 2.14.1+cu130），v5 是在 v4 上继续做分级 score 兜底训练得到的推荐权重。全部为 modified versions。
- **方法参考（不含其资产）**：v5 的分级置信度校准/困难负例思路参考了尼康 EXPEED 7 社区公开项目 [YCX81/expeed7-models](https://github.com/YCX81/expeed7-models)（`measurement/train.py`、`measurement/README.md`）与 [ye602a/FurryKON](https://github.com/ye602a/FurryKON)（`docs/01_model_training_retrospective.md`）的公开文档；只借鉴方法，不使用其权重、固件或代码。
- **初始 C1 权重与 A7C 移植基础**：**[3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye)** — Sony A7R3A SA-AED Stage74 的鸟眼重训、C1 权重、坐标约定和真机验证。原项目版权 © 2026 3D6P-awa（A7R3A Research Contributors），采用 **《A7R3A 研究非商业许可 v1.0》**（见 [`models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`](../models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt)）。本仓库的 `models/*.bin` 是基于其 C1 的修改版，**已修改**，不代表原作者背书。
- **BirdGaze_v2 数据集**：[Tomas-Fitas-Santos/Bird_HKE](https://github.com/Tomas-Fitas-Santos/Bird_HKE)，Zenodo DOI **[10.5281/zenodo.20241043](https://doi.org/10.5281/zenodo.20241043)**。使用了 `BirdGaze_v2/birdgaze_corrected_subset` 中实际可用的 eBird 图片/修正标注（4 关键点：crown / left eye / right eye / beak tip；其余来源的图片未随 Zenodo 包分发，因此未使用）。数据集声明为学术、非商业研究用途；本仓库不重新分发该数据集。
- **CUB-200-2011**：[Caltech-UCSD Birds-200-2011](https://www.vision.caltech.edu/datasets/cub_200_2011/)，Wah et al.，DOI [10.22002/D1.20098](https://doi.org/10.22002/D1.20098)。使用了其 eye part locations（left eye / right eye）做监督与离线评测；官方条款限非商业研究/教育，本仓库不重新分发该数据集。
- **Sony / 原厂权重**：ILCE-7C FW2.00、SA-AED `0x0E` 架构与原厂 `sa_aed.bin` 归 Sony 所有；本仓库不分发原厂固件或 `sa_aed.bin`。「原厂动物」选项只是在运行时解除 RAM 覆盖。上游 3D6P-awa 的候选权重本身也基于用户自行合法提取的原厂权重，仅供互操作性研究。
- **模组框架**：MLV2 / `a7c_boot` / `sony-a7c-open-plugin`（waisiwei 等）提供 A7C SD 加载与 SMOD v2 接口。`BirdEye.mod` 无 hook，只使用 SMOD 子菜单/lifecycle。
- **UXC 字符串表定位**：菜单运行期改写使用 **[qn06142/zv-e10-re](https://github.com/qn06142/zv-e10-re)** 的 UXC/string-table 格式研究作为参考（`string_<lang>_f.uxc` 的结构、`动物` 在 `string_simplifiedchinese_f.uxc` 的偏移/记录）。这是 zxc 修改的独立小实现。

### 训练/评测数据实际用量（摘要）

- CUB 官方 train：5,813 个可用眼点组；官方 test：5,616 图 / 11,716 眼点（离线评测）。
- BirdGaze_v2 corrected subset eBird：train 2,579 图；val 260 图 / 1,039 眼点；test 395 图 / 1,580 眼点（test 仅最终评测）。
- v3：C1 → 公开数据 v2 ep04（4 epoch, lr 6e-5, 平衡正负采样）→ 低学习率续训 2 epoch（lr 2e-5）。训练目标/实现沿用上游 C1 的 Stage74 固定点量化感知 loss/schedule（N0–N6 72 个 op 张量）。没有使用 HRNet 软标签教师；使用的是 BirdGaze corrected labels 直接监督（hard-label distillation）。没有使用相机私拍图，也没有生成/发布新数据集。
- v4：从 v3 出发的优先级加权续训。新增公开训练集构造的解剖分层眼外负例（头区 14,944 / 身区 46,825 / 背景 19,539 窗；CUB train `part_locs` + eBird train crown/beak-tip/bbox 几何），眼正窗/头/身/背景权重 1.2/1.25/0.9/0.55；数据增广强制负例窗口不含可见眼。评估用 CUB test（`part_locs`）与 eBird val/test（crown/beak-tip/bbox），这些留出图像从未用于训练。离线评测数据留出为公开数据集官方切分；eBird test 不参与训练，本轮主要用于最终核对。
- v5：从 v4 出发的分级 score 续训（`public_v10_graded` → `public_v11_graded` ep04），目标 眼1.0 / 头0.62 / 身0.55 / 背景0；把旧 `neg_off`/`neg_hard` 按可见部位重分成头 8,616 / 身 2,234 / 背景 5,556 窗并加入；16,000 样本/epoch，头/身/背景采样 5,000/5,000/12,000（v11），权重 眼1.2/头1.0/身0.8/背景1.6。留出集仍是上述 CUB test / eBird val/test；未用相机私拍图。

## 许可与限制

- 本仓库代码/文档沿用根 [LICENSE](../LICENSE)（MIT）；**但 `models/*.bin` 权重是上游 C1 的修改衍生作品，适用《A7R3A 研究非商业许可 v1.0》**：仅限个人学习、非商业研究与非营利教学；未经版权所有者书面许可禁止商用、倒卖、转售、付费再分发/付费墙；再分发时须附带该许可、保留署名/来源链接并说明已修改。Sony 原始权重及相关知识产权不授予任何额外权利。
- `v5`/`v4`/`v3`/`v2`/`c1`/`v1` 仍是研究候选：64×64 小窗/偏心、追焦移动、OOB 边缘、羽毛/文字假阳、ROI 覆盖等风险未彻底解决；v5 的分级兜底只在公开数据离线验证，**尚未上机**；它提高了眼召回，也把头/身窗从“负类”改为“次级落点”，但纯背景窗≥Tlow 比 v4 升高（eBird val 13.1→20.4%，test 11.9→24.3%），无鸟空帧误触发风险增加。若仍想最少背景误报可继续用 v4；若想让相机对头/身兜底可试 v5。**v1 的负样本过自信，仅作历史对照，不在菜单**。生产使用前请自行评估，不建议依赖它代替原厂对焦。
- 改机有风险；若异常，断电/拔电池并移除 `SD:/mods/BirdEye.mod` 可回到原厂。不提供任何担保。
