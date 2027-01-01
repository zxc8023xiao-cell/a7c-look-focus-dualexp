<div align="center">

# A7C LOOK · 闭环对焦包围 & 双重曝光 & 鸟眼模型

**Sony ILCE-7C（FW 2.00）机内功能模组 —— 不接手机、不接电脑，相机自己完成闭环对焦包围、双重曝光与鸟眼模型切换。**

![Camera](https://img.shields.io/badge/Camera-Sony%20ILCE--7C-2ea44f?style=flat-square)
![Firmware](https://img.shields.io/badge/Firmware-2.00-blue?style=flat-square)
![Version](https://img.shields.io/badge/Version-v0.15.0-8250df?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

</div>

> [!WARNING]
> 这是个人研究项目，**不是 Sony 官方功能**。仅适配 **ILCE-7C / 固件 2.00**，依赖第三方 MLV2 模组框架（本仓库不包含）。修改相机内部行为有风险（重启、卡死、SD 卡数据等），请先备份存储卡，自行承担使用风险。

> [!IMPORTANT]
> **这不是普通的（开环步进）对焦包围，而是闭环对焦包围。** 普通对焦包围按预设步数/时长盲走，无法确认镜头是否真的到位；本模组每一步都用 **`FocusDist` 实时对焦距离反馈** 闭环控制，到位（±0.80 位置点）才拍，丢步会重试，走不到会中止而不是乱拍。
>
> Mods 菜单里它的显示名是「对焦包围」，但功能上是 **FocusDist 闭环对焦包围**。

---

## 🐦 BirdEye 鸟眼模型切换（v0.15.0：精简为 v4优先级 / C1基础 / 原厂动物）

**`BirdEye.mod`** 是 A7C FW2.00 的鸟眼识别模型选择器：它从 SD 卡 `BirdEye/` 读取权重，在 RAM 中覆盖 `/usr/sabin/sa_aed.bin`，不写 Flash。进入 **`MENU → Mods → 鸟眼模型 → 识别模型`**，v0.15.0 起只保留 3 项：

```text
v4优先级（默认） | C1基础 | 原厂动物
```

- 需要把 [`mods/BirdEye.mod`](mods/BirdEye.mod) 放 `SD:/mods/`，并把 [`models/v4.bin`](models/v4.bin)、[`models/c1.bin`](models/c1.bin) 放 `SD:/BirdEye/`。旧的 `v1/v2/v3/v5.bin`、`factory.bin` 已不在菜单/当前包，可从 SD 删除（旧版本见 git tag `v0.14.1` 及更早）。
- 鸟眼模型下，原菜单的「拍摄主体检测 → 动物」会显示为「鸟类」；选「原厂动物」会解除 RAM 覆盖并恢复原厂权重与文字。重启后不记忆选择，回默认 `v4优先级`。
- **`v4优先级`（默认，推荐）**：从 C1 → v2 → v3 继续，用 CUB-200-2011 + BirdGaze_v2 eBird 公开眼点微调的**优先级加权**版：眼窗是唯一正类，头/身/背景无眼窗口当分层难负例压制。公开留出 CUB test mean 2.997 / hit@3 67.7%；eBird val 7.30 / 28.0%；eBird test 7.77 / 21.9%。用户实机反馈 v3→v4“眼更准”，但背景仍有、头/身识别很少。
- **`C1基础`**：最早的 A7C 0x0E 移植基础（A7R3A C1 移植），即所有改进的起点。
- **已退出/不再分发**：v5分级兜底（把 score 改成 眼1.0 > 头0.62 > 身0.55 > 背景0）在 v0.14.0 短暂默认后，用户实机反馈“**v5 背景明显多了**”，与离线纯背景窗≥Tlow eBird val 13.1%→20.4% 一致 → v0.14.1 改回 v4默认，v0.15.0 直接退出菜单并删除文件；v1/v2/v3 历史实验也退出。COCO 背景负例、score-head-only 精修等后续实验均未达到“背景下降且眼召回不降”，未采用。完整历史与数据在 [docs/bird-eye.md](docs/bird-eye.md)。
- **来源 & 许可：** 初始 C1 / Stage74 研究来自 [3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye)（A7R3A Research Non-Commercial License v1.0）；数据来自 [BirdGaze_v2 / Bird_HKE](https://github.com/Tomas-Fitas-Santos/Bird_HKE)（DOI [10.5281/zenodo.20241043](https://doi.org/10.5281/zenodo.20241043)）与 [CUB-200-2011](https://www.vision.caltech.edu/datasets/cub_200_2011/)（DOI [10.22002/D1.20098](https://doi.org/10.22002/D1.20098)）。方法参考尼康 EXPEED7 社区公开文档，不含其权重/代码。`models/*.bin` 为修改衍生权重，**非商业研究使用**，许可与完整来源见 **[docs/bird-eye.md](docs/bird-eye.md)** 及 [`models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`](models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt)。

> 研究候选，非 Sony 官方功能；公开数据指标非相机实测；无量化相机 A/B，不保证实机表现。`v4优先级` 是目前实机用过的最稳档。

---

## 📷 实拍样张

### 闭环对焦包围 · FocusBracket

![FocusBracket comparison](assets/focus-bracket-comparison.jpg)

一张是「近处清楚、远处虚」，一张是「远处清楚、近处虚」，最后是把整组包围在电脑上合的景深合成图。

| 起点 · 近处合焦 | 终点 · 远处合焦 | 景深合成 |
| --- | --- | --- |
| ![start](assets/focus-bracket-start.jpg) | ![end](assets/focus-bracket-end.jpg) | ![stacked](assets/focus-bracket-stacked.jpg) |

> 实拍原图（6000×4000）：[起点 DSC07948](samples/DSC07948-bracket-start.JPG) · [终点 DSC07952](samples/DSC07952-bracket-end.JPG) · [合成图 PNG](samples/focus-stacked-composite.png)

### 双重曝光 · DblExp

![Double exposure sample](assets/double-exposure.jpg)

> 机内直出样片 [DSC07930.JPG](samples/DSC07930-double-exposure.JPG)（1616×1080，早期版本机内直出）；这是一张对着屏幕拍摄的测试图：花朵与人物面部叠合。

---

## 🖥 菜单样式

**FocusBracket 闭环对焦包围浮层**（640×480 半透明浮层，取景画面直接可见）：

![FocusBracket menus](assets/ui-focusbracket-menus.png)

> 上图按 v0.11.14 实际代码的坐标、颜色与文案渲染，是菜单样式示意（非真机截图）。
> 单张：[第 0 页 · 闭环范围](assets/ui-focusbracket-page0.png) · [第 1 页 · 高级 / 原生步进](assets/ui-focusbracket-advanced.png) · [设置起点子页](assets/ui-focusbracket-setting.png)

**DblExp 双重曝光**使用 MLV2 的原生 Mods 子菜单（相机出厂的菜单样式）：

```text
机内双曝
  模式        滤色 | 明亮 | 平均 | 加法 | 黑暗
  残影        40% | 关闭
  拍完行为    连续两张组 | 单次拍完停
```

---

## ✨ 两个功能

| | 闭环对焦包围 `FocusBracket` | 双重曝光 `DblExp` |
| --- | --- | --- |
| 一句话 | FocusDist 实时反馈，闭环移动到每个目标后拍一张 | 连拍两张，相机内部把两张叠成一张 |
| 核心 | `FocusDist` 实时测距闭环 | 原生 `MprIf::WriteStill` 机内合成 |
| 机内 | ✅ 不接手机 / 电脑 | ✅ 不接手机 / 电脑 |
| 输出 | 多张 6000×4000 JPEG（+ 其它原厂格式，视机内设置） | 1 张正常首图 + 1 张合成图 |
| 版本 | v0.11.14 | v0.11.14 |

### 闭环对焦包围 FocusBracket

- **真正的闭环对焦包围**：每一步都通过 `getModelInfo(11,4)` 读回镜头真实对焦距离 `FocusDist`（mm），用误差计算下一次步进；不是按固定步数盲走的普通对焦包围。
- **范围包围**：设定 `起始位置` / `结束位置`（0 = 近端限位，100 = 无穷远），张数 1–299，拍摄前延时 0–30 秒；支持反向（起点 > 终点）。
- **位置刻度**：`位置 = 100 × (1 − 近端FD / 当前FD)`，近端限位由每次开始前自动 homing 得到。
- **手动定起点 / 终点**：进入透明的手动对焦子页，实时显示 FD / 位置 / MF-AF，转对焦环到合适位置后按 OK 记录。
- **高级页**：原生步进模式（步进档位 1–10、0→+ / 0→−→+ 顺序、稳定延时 100–2000 ms）、自动切 MF（尽力而为）、单步测试。
- **失败不硬拍**：某个目标走不到位会中止整组并提示，而不是在错误位置拍一张。
- **v0.11.13/14 稳健性修复**：拍完一张后相机写卡期间会静默丢弃对焦脉冲；现在会耐心重试（`clos nochange`），等 500 ms 稳定窗口后再判定目标，并且 getModelInfo 读失败会自动重读。

### 双重曝光 DblExp

- **机内合成**：第一张照常拍下并保存；第二张拍摄时，在相机内部完成混合并把同一张照片直接存成合成图 —— 相机原生入库，`▶` 直接回放。
- **5 种混合模式**：滤色 / 明亮 / 平均 / 加法 / 黑暗。
- **取景残影**：第一张拍完后，实时取景上会叠加 40% 的残影作为第二张的对位参考；可关闭。v0.11.12 起同步到 `VdfIf::update_osd`，逐帧补绘、不闪屏、不覆盖原厂 HUD。
- **拍完行为**：`连续两张组`（拍完继续拍下一组）/ `单次拍完停`（一组后自动停止处理）。
- **回放可放大**：v0.11.14 起合成主图由 1616×1080 上采样到 **3232×2160** 重新编码（约 7MP），解决 1616×1080 图片回放不能放大的问题；screenNail / 缩略图保持原尺寸流程。

---

## 📦 下载

| Mod | 版本 | 大小 | SHA-256 |
| --- | --- | --- | --- |
| [`mods/FocusBracket.mod`](mods/FocusBracket.mod) | v0.11.14 | 38,852 B | `09be0521526416953585584d2d06e41eab887dc2f6eb53d0ac2a2eb0baa27add` |
| [`mods/DblExp.mod`](mods/DblExp.mod) | v0.11.14 | 30,984 B | `d6a54bdf11ddf31ab073970569dd65ab44c61281fa72c4699557ca695b1f77b1` |
| [`mods/BirdEye.mod`](mods/BirdEye.mod) | v0.15.0 | 3,420 B | `244e8d2b514f473a839838ba56a66b366cacb81bf77353577932846cb1882d99` |

完整校验见 [`checksums.sha256`](checksums.sha256)。把需要的 `.mod` 放到 SD 卡 `/mods/` 目录即可，无需刷固件。

---

## 🚀 安装（简要）

> 前提：相机已安装 **MLV2 模组框架**（如 `a7c-open-plugin` / `a7c_boot` 的 SD 启动环境）并能看到 **MENU → Mods** 页面。

1. 将 [`mods/FocusBracket.mod`](mods/FocusBracket.mod) 和/或 [`mods/DblExp.mod`](mods/DblExp.mod) 复制到 SD 卡根目录的 `mods/` 文件夹。
   BirdEye 另需把 [`mods/BirdEye.mod`](mods/BirdEye.mod) 放 `SD:/mods/`，两个 `models/*.bin`（v4.bin、c1.bin）放 `SD:/BirdEye/`（文件名不变）。
2. 插入 SD 卡开机（装好模组后首次启动较慢是正常的）。
3. `MENU` → 切到 **Mods** 页 → 找到 **对焦包围 / 机内双曝 / 鸟眼模型**（中文名）。
4. 打开对应模组，按屏幕上的设置页/原生子菜单操作。

详细步骤与注意事项见 **[docs/install.md](docs/install.md)**。

---

## 📖 文档

- **[docs/install.md](docs/install.md)** —— 安装、首次设置、常见问题
- **[docs/focus-bracket.md](docs/focus-bracket.md)** —— 闭环对焦包围完整说明（闭环原理、参数、调参建议、限制）
- **[docs/double-exposure.md](docs/double-exposure.md)** —— 双重曝光完整说明（5 种模式、取景残影、出图规格）
- **[docs/bird-eye.md](docs/bird-eye.md)** —— BirdEye 鸟眼模型选择器、模型指标、来源与许可
- **[RELEASE_NOTES.md](RELEASE_NOTES.md)** —— 版本说明（v0.11.14 等）
- **[samples/README.md](samples/README.md)** —— 样张来源与参数说明

```text
.
├── mods/                    # .mod 成品（放进 SD:/mods/）
│   ├── FocusBracket.mod     # 闭环对焦包围 v0.11.14
│   ├── DblExp.mod           # 双重曝光 v0.11.14
│   └── BirdEye.mod          # 鸟眼模型选择器 v0.15.0（3项：v4优先级/C1基础/原厂动物）
├── models/                  # 两个 A7C 0x0E 鸟眼权重（v4.bin 默认 + c1.bin 基础）
├── docs/                    # 安装、功能说明
├── assets/                  # README 用压缩预览图 + 菜单样式示意图
├── samples/                 # 桌面样张原文件（全分辨率，原始 EXIF）
├── tools/make_assets.py     # 由 samples 重新生成 assets
├── tools/make_menu_mocks.py # 由代码坐标/颜色/文案生成 FocusBracket 菜单示意图
├── checksums.sha256
├── RELEASE_NOTES.md
└── LICENSE
```

---

## ⚠️ 已知限制

- 仅支持 **Sony ILCE-7C，固件 2.00**。其它机身/固件不兼容，请勿尝试。
- 需要 **MLV2 模组管理器**；本仓库只提供 `.mod` 文件、文档和样张，不包含加载器。
- **闭环对焦包围**：依赖镜头返回的 `FocusDist`。自动切 MF 是“尽力而为”，建议先把相机/镜头设为 MF 再开始；拍摄中不要转对焦环或变焦。未能收敛时会中止整组。
- **双重曝光**：合成源是相机 1616×1080 的 screenNail 预览流，主图 3232×2160 是上采样结果，细节不等同于 24MP 原图；建议使用 JPEG 拍摄（RAW / RAW+JPEG 未验证）。第一张会作为正常照片保留。
- **BirdEye**：仅 FW 2.00 + MLV2/`a7c_boot`；只改 RAM 中 Stage74 权重，不改 Flash；是研究候选，不是 Sony 原厂鸟眼功能。当前只保留 `v4优先级`（默认，实机最稳档）与 `C1基础`；v5分级兜底经实机反馈“背景明显多了”已退出，v1/v2/v3 历史权重也已从当前包移除。无量化相机 A/B，不保证实机表现；详见 `docs/bird-eye.md`。
- 修改相机内部流程存在风险，详见顶部警告。

---

## 🙏 致谢

- **MLV2 / `sony-a7c-open-plugin`、`a7c_boot`**（waisiwei 等）—— 提供了 A7C 的模组加载与常驻框架。
- **[3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye)** —— A7R3A SA-AED Stage74 鸟眼重训、C1 权重、坐标约定与真机验证；本仓库 BirdEye 是它的 A7C 修改衍生作品，按其《A7R3A 研究非商业许可 v1.0》使用。
- **[BirdGaze_v2 / Tomas-Fitas-Santos/Bird_HKE](https://github.com/Tomas-Fitas-Santos/Bird_HKE)**（Zenodo DOI 10.5281/zenodo.20241043）与 **[CUB-200-2011](https://www.vision.caltech.edu/datasets/cub_200_2011/)** —— 公开鸟眼关键点标注数据，仅作非商业研究；本仓库不重新分发数据集。
- **[qn06142/zv-e10-re](https://github.com/qn06142/zv-e10-re)** —— UXC / `string_<lang>_f.uxc` 字符串表格式研究参考。
- **[nolan2628/ZVE10-Plugin](https://github.com/nolan2628/ZVE10-Plugin)** —— 对焦包围的思路与 FocusDrive 时序参考。
- **[PCIEARIA/A6400-Extra-Menu](https://github.com/PCIEARIA/A6400-Extra-Menu)** —— 机内双重曝光的思路来源（A6400 版）。
- 以及所有公开 Sony 相机研究资料的作者。

## 📄 License

代码与文档 [MIT](LICENSE) · 非官方项目，与 Sony 无关。

`models/*.bin` 权重为上游 C1 的修改衍生作品，适用《A7R3A 研究非商业许可 v1.0》（见 [`models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`](models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt)），**仅限非商业研究，禁止商用/倒卖/付费再分发**。本仓库不包含 Sony 原厂固件。
