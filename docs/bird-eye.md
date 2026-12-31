# BirdEye — A7C 鸟眼模型选择模组

> 仅适用于 **Sony ILCE-7C（α7C）/ 固件 2.00**，依赖已安装的 **MLV2 / `a7c_boot` SD 模组底座**。这是非官方研究项目，不是 Sony 功能。

**BirdEye.mod**（SMOD v2，无 hook，开机自动启用）在 `MENU → Mods → 鸟眼模型 → 识别模型` 中提供模型切换：

```text
鸟眼模型
  识别模型    v3公开蒸馏 | v2公开蒸馏 | C1旧版 | v1实验 | 原厂动物
```

默认 `v3公开蒸馏`。切换后由 mod 把所选模型装载到相机 RAM；选择「原厂动物」会解除覆盖、回到相机 ROM 里的原厂 `sa_aed.bin`。**重启后选项目标回到默认 v3，不记忆上次选择**（后续可扩展）。

## 安装

1. 把 [`mods/BirdEye.mod`](../mods/BirdEye.mod) 复制到 `SD:/mods/`。
2. 把 `models/` 中四个文件复制到 `SD:/BirdEye/`，文件名必须保持：
   - `v3.bin`、`v2.bin`、`c1.bin`、`v1.bin`
3. 插卡开机（首次加载模组会稍慢），`MENU → Mods → 鸟眼模型`。
4. 进入子菜单后选 `识别模型`，左右切模型。鸟眼模型下菜单的「拍摄主体检测 → 动物」会显示为「鸟类」；回「原厂动物」会恢复「动物」。

`BirdEye.mod` 只负责选择/装载模型；不改变现有 FocusBracket / DblExp 等模组，也没有 `SMOD` hook 记录，可同卡共存。需要 `SD:/BirdEye/` 四个模型文件，是因为 mod 本体上限约 512 KB，而每个权重 1,075,588 B。它通过 Sony `Fsys_Open/Read/Close` 读 `B:/BirdEye/*.bin`，写入 `/tmp_bt/birdmnt/sa_aed.bin`（tmpfs），再 bind mount 到 `/usr/sabin/sa_aed.bin`。**mod 不写 Flash**；开机的 RAM 覆盖仅在选择/开 ON 时生效。

若 mod 未出现在 Mods 列表：确认根目录是 `mods/`（小写）、文件名是 `BirdEye.mod`、底座已安装并能加载其它 mod；删卡/拔电池可回到原厂状态。查看 `/setting/zvc/zvc-mod.log` 中的 `bird-*` 行可诊断（`bird-on-sel`、`bird-openrc`、`bird-readtotal`、`bird-bindmount`、`bird-memwrite` 等）。

## 模型

全部模型是同一套 **A7C SA-AED `0x0E` / Stage74 95-op int16** 结构，文件大小均为 1,075,588 B。模型不是新分类器：它们仍只是“动物眼/鸟眼”关键点网络，只是权重训练版本不同。

| 文件 | 菜单名 | 定位 | SHA-256 |
|---|---|---|---|
| `models/v3.bin` | v3公开蒸馏（默认） | 公开数据微调 v3 ep02，综合最好 | `3705d498ba5bb35f71545df45b790c4036ef67dac1486f780d1a09694d48d789` |
| `models/v2.bin` | v2公开蒸馏 | 公开数据微调 v2 ep04，接近 v3 | `66f929739b97d6c7098da4be594d23ae59aa8949364cdf1565e493acbeb9ded8` |
| `models/c1.bin` | C1旧版 | 旧 C1 移植（A7R3A C1 → A7C 0x0E） | `f4f3729277c629828bb96592587fb50a31af59ef7bdc760c9e16591f4d1b6a21` |
| `models/v1.bin` | v1实验 | 实验版；负例容易过自信，**不推荐日常用** | `17296290f48ec68170be9c09410afc6e4d4e864b50f715caa45cff8a7d51f1ac` |

`BirdEye.mod` SHA-256：`1ce11c7b1ff7ae280646ee8760fa4899150e4960b712674772f87681da0b9e51`（3,484 B）。「原厂动物」不需要/不包含原厂文件：它只解除 RAM 覆盖，露出相机自己 ROM 中的原厂 `sa_aed.bin`。

### 公开数据实测误差

误差单位为 Stage74 输出网格像素（64 格对应 ROI 边长；乘 ROI 边长/64 得原图像素）。每个留出图 2 个固定模拟 ROI；不是 A7C 相机实测。

| 模型 | CUB test mean | CUB hit@3 | BirdGaze eBird val mean | eBird val hit@3 | eBird test mean | eBird test hit@3 |
|---|---:|---:|---:|---:|---:|---:|
| C1 | 3.362 | 62.0% | 10.43 | 11.9% | 10.68 | 10.1% |
| v2 ep04 | 3.137 | 65.0% | 7.70 | 23.4% | 8.16 | 19.9% |
| **v3 ep02** | **3.120** | **65.2%** | **7.71** | **23.5%** | **8.12** | **20.3%** |

v3 在 CUB test 随机非眼负样本上 ≥Tlow（0.4928）比例 7.95%（C1 12.05%）；喙/脸硬负例 6.50%（C1 8.30%）。负样本平均分并不全部优于 C1，真实相机效果也未做量化 A/B。用户曾在上机对比后反馈 v3「比之前准了」。上述为公开数据离线指标，不构成对相机 AF 表现的保证。

## 来源 / Attribution

本项目是建立在公开研究与公开数据之上的**修改衍生作品**，不是从零原创的模型。来源与许可如下：

- **BirdEye 移植与训练**：`zxc8023xiao-cell`（本仓库）。v1/v2/v3 是在本机 CPU 上对 C1 的 Stage74 网络继续微调得到的 **modified versions**；v3 为推荐权重。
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

## 许可与限制

- 本仓库代码/文档沿用根 [LICENSE](../LICENSE)（MIT）；**但 `models/*.bin` 权重是上游 C1 的修改衍生作品，适用《A7R3A 研究非商业许可 v1.0》**：仅限个人学习、非商业研究与非营利教学；未经版权所有者书面许可禁止商用、倒卖、转售、付费再分发/付费墙；再分发时须附带该许可、保留署名/来源链接并说明已修改。Sony 原始权重及相关知识产权不授予任何额外权利。
- `v3`/`v2`/`c1`/`v1` 仍是研究候选：64×64 小窗/偏心、追焦移动、OOB 边缘、羽毛/文字假阳、ROI 覆盖等风险未彻底解决；**v1 的负样本过自信，仅作实验对照**。生产使用前请自行评估，不建议依赖它代替原厂对焦。
- 改机有风险；若异常，断电/拔电池并移除 `SD:/mods/BirdEye.mod` 可回到原厂。不提供任何担保。
