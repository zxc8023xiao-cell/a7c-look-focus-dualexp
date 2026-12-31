<div align="center">

# A7C LOOK · 闭环对焦包围 & 双重曝光 & 鸟眼模型

**Sony ILCE-7C（FW 2.00）机内功能模组 —— 不接手机、不接电脑，相机自己完成闭环对焦包围、双重曝光与鸟眼模型切换。**

![Camera](https://img.shields.io/badge/Camera-Sony%20ILCE--7C-2ea44f?style=flat-square)
![Firmware](https://img.shields.io/badge/Firmware-2.00-blue?style=flat-square)
![Version](https://img.shields.io/badge/Version-v0.14.1-8250df?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

</div>

> [!WARNING]
> 这是个人研究项目，**不是 Sony 官方功能**。仅适配 **ILCE-7C / 固件 2.00**，依赖第三方 MLV2 模组框架（本仓库不包含）。修改相机内部行为有风险（重启、卡死、SD 卡数据等），请先备份存储卡，自行承担使用风险。

> [!IMPORTANT]
> **这不是普通的（开环步进）对焦包围，而是闭环对焦包围。** 普通对焦包围按预设步数/时长盲走，无法确认镜头是否真的到位；本模组每一步都用 **`FocusDist` 实时对焦距离反馈** 闭环控制，到位（±0.80 位置点）才拍，丢步会重试，走不到会中止而不是乱拍。
>
> Mods 菜单里它的显示名是「对焦包围」，但功能上是 **FocusDist 闭环对焦包围**。

---

## 🐦 BirdEye 鸟眼模型切换（v0.14.1：默认回到 v4 优先级；v5 分级兜底可选）

**`BirdEye.mod`** 是 A7C FW2.00 的鸟眼识别模型选择器：它从 SD 卡 `BirdEye/` 读取候选权重，在 RAM 中覆盖 `/usr/sabin/sa_aed.bin`，不写 Flash。进入 **`MENU → Mods → 鸟眼模型 → 识别模型`** 可选：

```text
v5分级兜底 | v4优先级（默认） | v3公开蒸馏 | v2公开蒸馏 | C1旧版 | 原厂动物
```

- 需要把 [`mods/BirdEye.mod`](mods/BirdEye.mod) 放 `SD:/mods/`，并把 [`models/v5.bin`](models/v5.bin)、[`models/v4.bin`](models/v4.bin)、[`models/v3.bin`](models/v3.bin)、[`models/v2.bin`](models/v2.bin)、[`models/c1.bin`](models/c1.bin) 放 `SD:/BirdEye/`。（旧 `v1.bin` 已退出菜单）
- **实机反馈（v0.14.1）：** v0.14.0 默认 v5 时用户反馈“v5 背景明显多了”，与离线纯背景窗 ≥Tlow 从 v4 13.1% 升到 v5 20.4% 的代价一致。v0.14.1 把默认改回 **v4优先级**（低背景误报档）；v5分级兜底仍留在菜单中可选（高召回+头/身兜底档）。
- 鸟眼模型下，原菜单的「拍摄主体检测 → 动物」会显示为「鸟类」；选「原厂动物」会解除 RAM 覆盖并恢复原厂权重与文字。
- v1/v2/v3 是用 **BirdGaze_v2 corrected-subset eBird + CUB-200-2011** 公开眼点数据对 C1 微调的修改版。**v4优先级**（v0.13.0）把眼当唯一正类，头/身/背景无眼窗口当分层难负例压制：eBird val 有非眼窗 ≥Tlow 的图像 69.2% → 38.5%，但眼分数更保守。**v5分级兜底**（v0.14.0 默认；因实机背景明显增多，v0.14.1 起改为可选）改成同一个 score 的分级目标：**眼 1.0 > 头 0.62 > 身体 0.55 > 背景 0**，找不到眼时让头/身窗口作次级落点——eBird val 眼窗 ≥Tlow 75.0% → 80.8%，头窗 ≥Tlow 18.1% → 46.9%，身窗 13.1% → 28.1%；眼未达 Tlow 的图里 52.0% 可由头/身兜底（v4 32.3%）。定位也更好：CUB test mean 2.914 / eBird val 7.03 / eBird test 7.59（v4：2.997 / 7.30 / 7.77）。**代价：纯背景窗 ≥Tlow eBird val 13.1% → 20.4%、test 11.9% → 24.3%，无鸟空帧误触发可能比 v4 多；且 v5 尚未上机。** 要最少背景误报可继续选 v4优先级。
- **来源 & 许可：** 初始 C1 / Stage74 研究来自 [3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye)（A7R3A Research Non-Commercial License v1.0）；数据来自 [BirdGaze_v2 / Bird_HKE](https://github.com/Tomas-Fitas-Santos/Bird_HKE)（DOI [10.5281/zenodo.20241043](https://doi.org/10.5281/zenodo.20241043)）与 [CUB-200-2011](https://www.vision.caltech.edu/datasets/cub_200_2011/)（DOI [10.22002/D1.20098](https://doi.org/10.22002/D1.20098)）。v5 的分级校准/困难负例方法参考了尼康 EXPEED7 社区公开文档 [YCX81/expeed7-models](https://github.com/YCX81/expeed7-models) 与 [ye602a/FurryKON](https://github.com/ye602a/FurryKON)，不含其权重/代码。`models/*.bin` 为修改衍生权重，**非商业研究使用**，许可与完整来源见 **[docs/bird-eye.md](docs/bird-eye.md)** 及 [`models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`](models/LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt)。

> 该模块仍是研究候选，公开数据指标见文档；v5 已有实机反馈“背景明显多了”（v0.14.0 默认时），所以 v0.14.1 默认改回 v4优先级。重启后模型选择回默认 v4。`v1实验`（不在菜单）负例容易过自信，不建议使用。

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
| [`mods/BirdEye.mod`](mods/BirdEye.mod) | v0.14.1 | 3,516 B | `567cc67e804408a9c4515e0d70d638fd748288aef121974a7628105d2e4555bc` |

完整校验见 [`checksums.sha256`](checksums.sha256)。把需要的 `.mod` 放到 SD 卡 `/mods/` 目录即可，无需刷固件。

---

## 🚀 安装（简要）

> 前提：相机已安装 **MLV2 模组框架**（如 `a7c-open-plugin` / `a7c_boot` 的 SD 启动环境）并能看到 **MENU → Mods** 页面。

1. 将 [`mods/FocusBracket.mod`](mods/FocusBracket.mod) 和/或 [`mods/DblExp.mod`](mods/DblExp.mod) 复制到 SD 卡根目录的 `mods/` 文件夹。
   BirdEye 另需把 [`mods/BirdEye.mod`](mods/BirdEye.mod) 放 `SD:/mods/`，五个 `models/*.bin` 放 `SD:/BirdEye/`（文件名不变）。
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
│   └── BirdEye.mod          # 鸟眼模型选择器 v0.14.1（权重在 models/ → SD:/BirdEye/）
├── models/                  # 六个 A7C 0x0E 鸟眼权重（v4默认/v5/v3/v2/c1；v1历史，不在菜单）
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
- **BirdEye**：仅 FW 2.00 + MLV2/`a7c_boot`；只改 RAM 中 Stage74 权重，不改 Flash；是研究候选，不是 Sony 原厂鸟眼功能。v3 经用户上机反馈“比之前准了”，但没有量化相机 A/B。v4 优先级在 v0.13.0 默认时用户反馈“眼睛和背景识别比较多，其它部位很少”→ 做 v5 分级兜底；v0.14.0 默认 v5 实测后用户反馈“**v5 背景明显多了**”，与离线纯背景窗≥Tlow 从 13.1% 升到 20.4% 的代价一致 → v0.14.1 默认改回 **v4优先级**，v5 仍留菜单可选；权重的来源与许可见 `docs/bird-eye.md`。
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
