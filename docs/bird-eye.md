# BirdEye — A7C 鸟眼模型选择模组

> 仅适用于 **Sony ILCE-7C（α7C）/ 固件 2.00**，依赖已安装的 **MLV2 / `a7c_boot` SD 模组底座**。这是非官方研究项目，不是 Sony 功能。

**BirdEye.mod**（SMOD v2，无 hook，开机自动启用）在 `MENU → Mods → 鸟眼模型 → 识别模型` 中提供模型切换：

```text
鸟眼模型
  识别模型    v4优先级 | v3公开蒸馏 | v2公开蒸馏 | C1旧版 | v1实验 | 原厂动物
```

默认 `v4优先级`（v0.13.0 起；旧的 v3 仍可选）。切换后由 mod 把所选模型装载到相机 RAM；选择「原厂动物」会解除覆盖、回到相机 ROM 里的原厂 `sa_aed.bin`。**重启后选项目标回到默认 v4，不记忆上次选择**（后续可扩展）。

## 安装

1. 把 [`mods/BirdEye.mod`](../mods/BirdEye.mod) 复制到 `SD:/mods/`。
2. 把 `models/` 中五个文件复制到 `SD:/BirdEye/`，文件名必须保持：
   - `v4.bin`、`v3.bin`、`v2.bin`、`c1.bin`、`v1.bin`
3. 插卡开机（首次加载模组会稍慢），`MENU → Mods → 鸟眼模型`。
4. 进入子菜单后选 `识别模型`，左右切模型。鸟眼模型下菜单的「拍摄主体检测 → 动物」会显示为「鸟类」；回「原厂动物」会恢复「动物」。

`BirdEye.mod` 只负责选择/装载模型；不改变现有 FocusBracket / DblExp 等模组，也没有 `SMOD` hook 记录，可同卡共存。需要 `SD:/BirdEye/` 五个模型文件，是因为 mod 本体上限约 512 KB，而每个权重 1,075,588 B。它通过 Sony `Fsys_Open/Read/Close` 读 `B:/BirdEye/*.bin`，写入 `/tmp_bt/birdmnt/sa_aed.bin`（tmpfs），再 bind mount 到 `/usr/sabin/sa_aed.bin`。**mod 不写 Flash**；开机的 RAM 覆盖仅在选择/开 ON 时生效。

若 mod 未出现在 Mods 列表：确认根目录是 `mods/`（小写）、文件名是 `BirdEye.mod`、底座已安装并能加载其它 mod；删卡/拔电池可回到原厂状态。查看 `/setting/zvc/zvc-mod.log` 中的 `bird-*` 行可诊断（`bird-on-sel`、`bird-openrc`、`bird-readtotal`、`bird-bindmount`、`bird-memwrite` 等）。

## 模型

全部模型是同一套 **A7C SA-AED `0x0E` / Stage74 95-op int16** 结构，文件大小均为 1,075,588 B。模型不是新分类器：它们仍只是“动物眼/鸟眼”关键点网络，只是权重训练版本不同。

| 文件 | 菜单名 | 定位 | SHA-256 |
|---|---|---|---|
| `models/v4.bin` | v4优先级（默认） | v3 续训的**优先级加权**版：眼 > 头 > 身 > 背景；压低头/身/背景误报 | `ab06ce0d6036ce36c437efae686004a0fd5a7e585f1914c03befaedbd8f69182` |
| `models/v3.bin` | v3公开蒸馏 | 公开数据微调 v3 ep02（v0.12.0 默认）；定位误差略大、eBird 眼分数略高 | `3705d498ba5bb35f71545df45b790c4036ef67dac1486f780d1a09694d48d789` |
| `models/v2.bin` | v2公开蒸馏 | 公开数据微调 v2 ep04，接近 v3 | `66f929739b97d6c7098da4be594d23ae59aa8949364cdf1565e493acbeb9ded8` |
| `models/c1.bin` | C1旧版 | 旧 C1 移植（A7R3A C1 → A7C 0x0E） | `f4f3729277c629828bb96592587fb50a31af59ef7bdc760c9e16591f4d1b6a21` |
| `models/v1.bin` | v1实验 | 实验版；负例容易过自信，**不推荐日常用** | `17296290f48ec68170be9c09410afc6e4d4e864b50f715caa45cff8a7d51f1ac` |

`BirdEye.mod` SHA-256：`84bb1e912f80f5d8cd76d4d3f714c546d36424686516b4400b492e12a0555e41`（3,516 B，v0.13.0 增加 v4 选项/默认）。「原厂动物」不需要/不包含原厂文件：它只解除 RAM 覆盖，露出相机自己 ROM 中的原厂 `sa_aed.bin`。

### 公开数据实测误差

误差单位为 Stage74 输出网格像素（64 格对应 ROI 边长；乘 ROI 边长/64 得原图像素）。每个留出图 2 个固定模拟 ROI；不是 A7C 相机实测。

| 模型 | CUB test mean | CUB hit@3 | BirdGaze eBird val mean | eBird val hit@3 | eBird test mean | eBird test hit@3 |
|---|---:|---:|---:|---:|---:|---:|
| C1 | 3.362 | 62.0% | 10.43 | 11.9% | 10.68 | 10.1% |
| v2 ep04 | 3.137 | 65.0% | 7.70 | 23.4% | 8.16 | 19.9% |
| v3 ep02 | 3.120 | 65.2% | 7.71 | 23.5% | 8.12 | 20.3% |
| **v4 优先级（推荐）** | **2.997** | **67.7%** | **7.30** | **28.0%** | **7.77** | **21.9%** |

v4 在 CUB test 的 hit@5 为 84.5%（v3 83.7%），eBird val 45.6%（43.1%），eBird test 40.2%（37.0%）。v4 的代价是眼分数更保守：eBird val 眼窗 ≥Thigh 的比例 v3 42.1% → v4 37.9%，≥Tlow v3 67.9% → v4 62.5%。

常规负例（公开训练集同分布，2,000 个）上 v4 不低于 v3：随机非眼窗 ≥Tlow 8.50% → 7.00%，喙/脸硬负 6.50% → 5.65%，CUB test 随机非眼 7.95% → 7.45%。v3 在 CUB test 随机非眼负样本上 ≥Tlow（0.4928）为 7.95%（C1 12.05%），喙/脸硬负例 6.50%（C1 8.30%）。用户曾在上机对比后反馈 v3「比之前准了」，v4 尚无上机数据。上述为公开数据离线指标，不构成对相机 AF 表现的保证。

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

## 来源 / Attribution

本项目是建立在公开研究与公开数据之上的**修改衍生作品**，不是从零原创的模型。来源与许可如下：

- **BirdEye 移植与训练**：`zxc8023xiao-cell`（本仓库）。v1/v2/v3 是在本机 CPU 上对 C1 的 Stage74 网络继续微调得到的 **modified versions**；v4 是在 v3 上做优先级加权续训（RTX 3080 GPU，CUDA torch 2.14.1+cu130）得到的推荐权重。全部为 modified versions。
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

## 许可与限制

- 本仓库代码/文档沿用根 [LICENSE](../LICENSE)（MIT）；**但 `models/*.bin` 权重是上游 C1 的修改衍生作品，适用《A7R3A 研究非商业许可 v1.0》**：仅限个人学习、非商业研究与非营利教学；未经版权所有者书面许可禁止商用、倒卖、转售、付费再分发/付费墙；再分发时须附带该许可、保留署名/来源链接并说明已修改。Sony 原始权重及相关知识产权不授予任何额外权利。
- `v4`/`v3`/`v2`/`c1`/`v1` 仍是研究候选：64×64 小窗/偏心、追焦移动、OOB 边缘、羽毛/文字假阳、ROI 覆盖等风险未彻底解决；v4 的头/身/背景优先级只在公开数据离线验证，尚未上机；**v1 的负样本过自信，仅作实验对照**。生产使用前请自行评估，不建议依赖它代替原厂对焦。
- 改机有风险；若异常，断电/拔电池并移除 `SD:/mods/BirdEye.mod` 可回到原厂。不提供任何担保。
