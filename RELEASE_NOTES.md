# 版本说明

## v0.15.0 · 2027-01-01

**精简为 3 项菜单：`v4优先级（默认） | C1基础 | 原厂动物`。**

- 用户要求“只留 v4、最早的基础模型、原厂动物”。当前 release 仅含 `models/v4.bin`（`ab06ce0d…f69182`，未改）+ `models/c1.bin`（`f4f37292…1b6a21`）；**移除** `v1.bin / v2.bin / v3.bin / v5.bin`（旧版见 git tag `v0.14.1` 及更早）。SD 上旧 `BirdEye/v1,v2,v3,v5.bin` 与 `factory.bin` 可删，mod 不读。
- `BirdEye.mod` 重建（SMOD v2，无 hooks）：`BIRD_SELMAX=2`（0→`B:/BirdEye/v4.bin`，1→`c1.bin`，2=原厂 umount）；3,420 B，SHA-256 `244e8d2b514f473a839838ba56a66b366cacb81bf77353577932846cb1882d99`。
- **v4 精修结果（未采用，v4.bin 没变）**：按“score-head-only + v4 高分训练负例过采样”跑了三组 101 参数（`w_6_29` 100 + `w_6_30` bias）的保守精修（`public_v15/v16/v17_scorehead*`）：
  - v15 pos_weight 1.2：eBird val 整图非眼窗≥Tlow 38.5%→**30.8%**，但眼窗≥Tlow 75.0%→71.2%、≥Thigh 52.3%→48.5%（丢召回，未过门）。
  - v17 pos_weight 1.5：眼≥Tlow 75.0%持平，≥Thigh 52.3%→51.2%，非眼≥Tlow 38.5%→37.7%（基本持平，不达门）。
  - v16 pos_weight 2.0：眼≥Tlow 78.5%、≥Thigh 55.4% 更高，但非眼≥Tlow 46.9%、CUB test 21.9%（背景/误报变差，未过门）。
  - 仅改 2 个 op 文件（op29/op30），坐标头与其它 93 op 完全不动；结论：在 v4 上只调 score 头加难负例只能在“眼召回 ↔ 非眼误报”之间移动，未找到双改善点 → **保持原 v4 默认**（并把 101 参数精修留工作区）。
- 另修：GPU 训练进程在全部 epoch 文件/日志落盘后退出时偶发 `0xC0000005`（Windows 弹窗 python.exe 应用错误“引用了 0x1 内存”）。原因是 CUDA/torch 2.14.1 teardown（共享 venv）。训练脚本已在刷新 stdout/stderr 后 `os._exit(0)` 跳过析构器；smoke test 退出码 0。该弹窗**不影响已保存的 ckpt**。
- Release zip `a7c-bird-eye-mod-v0.15.0.zip`：938,812 B，SHA-256 `247c934eda5039084d6527985effdd2ffe85b8128038b15514706012334088e6`，仅含 `BirdEye/{v4,c1}.bin` + LICENSE/MODELS/README + `mods/BirdEye.mod`。
- 2027-01-01 09:40 上海：SD 仍未插在 PC（只有 C:），未写卡/未做相机实测；仓库/Release 通过 GitHub REST API。v4 实机反馈沿用此前（v3→v4 眼更准、背景仍有、头/身少）。

---

## v0.14.1 · 2026-12-31

**实机反馈修正：默认从 v5分级兜底改回 v4优先级。**

- v0.14.0 把 v5 设为默认后，用户实机测试反馈“**v5 背景明显多了**”。这与离线代价一致：纯背景窗 ≥Tlow eBird val 13.1%→20.4%、eBird test 11.9%→24.3%（v4→v5）。v5 的头/身兜底/定位提升伴随无鸟空帧误触发上升，不适合作为默认。
- v0.14.1 仅重建 `mods/BirdEye.mod`：选项仍 6 项 `v5分级兜底 | v4优先级 | v3公开蒸馏 | v2公开蒸馏 | C1旧版 | 原厂动物`，**子菜单默认 index 改为 1 = v4优先级**。重启后回默认 v4；想试兜底仍可手动切 v5分级兜底。权重文件不变（`v4.bin` 仍 `ab06ce…`，`v5.bin` 仍 `f3f4ac…`）。
- `BirdEye.mod` 3,516 B，SHA-256 `567cc67e804408a9c4515e0d70d638fd748288aef121974a7628105d2e4555bc`。
- Release zip `a7c-bird-eye-mod-v0.14.1.zip`：2,799,693 B，SHA-256 `698dae526d24ac94d86123dfc3908acd0eb76dbdae40f8792a948ac72b32061b`。本地 `release_v0.14.1\`。SD 若已插回 PC 需覆盖 `BirdEye.mod`（`v5.bin` 已在，不用删）。
- 22:15 上海：SD 未连 PC（只剩 C:），未写卡；发布/验证仍只走 GitHub API + 离线。v6（COCO 负例）实验未发布，详见工作区报告。

---

## v0.14.0 · 2026-12-31

新增 **v5 分级兜底**（`models/v5.bin`）并设为 BirdEye 默认；回应“眼睛和背景识别比较多，其它部位很少”的反馈。

- 与 v4的区别：v4 把眼当唯一正类、头/身/背景都压成 0；v5 在**同一个 score 输出**上改为分级 priority：**眼 1.0 > 头 0.62 > 身 0.55 > 背景 0**（Tlow=0.4928, Thigh=0.8 不变）。眼找不到时相机可接受头/身窗为次级落点。没有新增检测头/没有改阈值/没有改指令图。
- 训练：从 v4 续训（`public_v10_graded` → `public_v11_graded` ep04）；旧 `neg_off/neg_hard` 按可见部位重分成头 8,616 / 身 2,234 / 背景 5,556 窗（`neg_legacy_graded_train.json`）；每 epoch 16,000 样本、头/身/背景采样 5,000/5,000/12,000，权重 眼1.2/头1.0/身0.8/背景1.6。只用公开 CUB/eBird 训练集。方法参考尼康 EXPEED7 社区公开文档（YCX81/expeed7-models、ye602a/FurryKON），不含其权重/代码。
- 公开留出（离线，非相机实测）：CUB test mean 2.914 / hit@3 68.9% / hit@5 85.2%（v4: 2.997 / 67.7 / 84.5）；eBird val 7.03 / 31.4% / 47.4%（v4: 7.30 / 28.0 / 45.6）；eBird test 7.59 / 24.7% / 42.2%（v4: 7.77 / 21.9 / 40.2）。eBird val 眼窗 ≥Tlow 75.0%→80.8%、≥Thigh 52.3%→55.0%；头窗 ≥Tlow 18.1%→46.9%、身窗 13.1%→28.1%；眼未达 Tlow 的图有 52.0% 可由头/身兜底（v4 32.3%）；最高分候选落在鸟体（眼/头/身）80.8%→89.2%，背景/无 19.2%→10.8%。
- 代价：纯背景窗 ≥Tlow 上升——eBird val 13.1%→20.4%，eBird test 11.9%→24.3%，CUB test 5.3%→8.6%；无鸟空帧误触发可能比 v4 多。eBird test 中眼≥Tlow 但被头/身分数反超 4.6%→8.9%。**v5 尚未上机**，保守选 v4优先级。
- 由 v9（只加结构化负例 → 背景分被抬到 0.7，否决）→ v10（加旧负例分级 + 背景加权，仍偏高）→ v11（背景权重 1.6 / 每 epoch 12k 背景采样）迭代而来；v12 续训召回略高但反超/背景更多，未采用。
- mod：v0.14.0 `BirdEye.mod` 3,516 B，SHA-256 `6ce58a089e851808c1246606d5cef62b7f33e71abeb59a799eef9704efdef29a`；子菜单 6 项 `v5分级兜底（默认）| v4优先级 | v3公开蒸馏 | v2公开蒸馏 | C1旧版 | 原厂动物`（v1实验退出菜单，文件留 repo）。
- `models/v5.bin` 1,075,588 B，SHA-256 `f3f4ac79c5789d373092182ec62ca2f238f224c154a52f16b4add667d62dca30`（MD5 `1d2e332f585a73ea96a64f4662545fa8`，SUM32 `0x643a4c05`）。SD 需新增 `BirdEye/v5.bin`；覆盖 mod 后若没有 v5.bin，默认选择会 open 失败回到原厂。
- 2026-12-31 21:39 上海：本版只完成离线验证与 GitHub Release；相机未连（此前报未检测到）+ SD 卡已从 PC 拔出，**未做 RAM bind / SD 实测**。来源与许可同前（上游 C1 修改衍生，非商业研究）。

---

## v0.13.0 · 2026-12-31

新增 **v4 优先级权重**（`models/v4.bin`）并设为 BirdEye 默认模型；针对用户反馈“v3 识别还是会跑到其它地方”。

- 思路：眼窗是唯一正类，按“眼 > 头 > 身 > 背景”给无眼难负例分层加权——眼正窗 1.2、头区（喙/冠/额/枕/喉）1.25、身区（背/腹/胸/翅/腿/尾）0.9、背景 0.55；旧随机非眼 0.8、旧喙/脸硬负 1.0。从 v3 出发，用 CUB-200-2011 train `part_locs` 与 eBird train crown/beak-tip/bbox 几何新增 14,944 个头区 / 46,825 个身区 / 19,539 个背景负例；增广时强制负例仍不含可见眼。眼/喙坐标损失与旧 score BCE 形式不变，没有改相机阈值/判定逻辑，没有新增检测头。
- 公开留出变化（v3 → v4，仅离线，不是相机实测）：eBird val 头区/身区/背景窗 ≥Tlow 15.4%/11.7%/9.7% → 4.7%/4.3%/3.4%；整图非眼窗最高分 ≥Tlow 69.2% → 38.5%；eyeWins 68.5% → 76.5%；safeLock 15.0% → 33.5%。eBird test：73.2% → 35.9% / 72.2% → 76.5% / 15.2% → 33.4%。CUB test 头/身区误报 12.8%/14.7% → 13.9%/14.4%，safeLock 71.1% → 73.4%。
- 定位误差也下降：CUB test mean 3.120 → 2.997（hit@3 65.2% → 67.7%）；eBird val 7.71 → 7.30（hit@3 23.5% → 28.0%）；eBird test 8.12 → 7.77（hit@3 20.3% → 21.9%）。常规负例 ≥Tlow：随机非眼 8.50% → 7.00%，喙/脸硬负 6.50% → 5.65%。
- 代价/限制：眼分数更保守（eBird val 眼窗 ≥Thigh 42.1% → 37.9%）；eBird val 仍有 38.5% 的图存在非眼窗 ≥Tlow，safeLock 仅 33.5%。**v4 尚未上机测试**；以上为公开数据指标，不保证实机 AF 表现。
- `BirdEye.mod` 更新：子菜单 6 项 `v4优先级（默认）| v3公开蒸馏 | v2公开蒸馏 | C1旧版 | v1实验 | 原厂动物`；原厂选项索引顺延到 5。现在 `SD:/BirdEye/` 需要 5 个模型文件（新增 `v4.bin`）。重启后仍回默认（现为 v4），不记忆上次选择。
- 文件：`BirdEye.mod` 3,516 B，SHA-256 `84bb1e912f80f5d8cd76d4d3f714c546d36424686516b4400b492e12a0555e41`；`models/v4.bin` 1,075,588 B，SHA-256 `ab06ce0d6036ce36c437efae686004a0fd5a7e585f1914c03befaedbd8f69182`（MD5 `07cbfe6dffc60b8375e81b0c4847f7c2`，SUM32 `0x8f278a95`）；其余哈希见 `checksums.sha256`。训练/评测脚本与完整数据在工作区 `a7c-bird-eye-distill`（修订见 [docs/bird-eye.md](docs/bird-eye.md)）。
- 2026-12-31 20:55 上海：发布时相机未连（cam.py 报未检测到相机）、无 SD 卡可写，因此本次仅完成离线验证与 GitHub Release；未做 RAM bind / SD 实机验证。来源与许可同 v0.12.0（上游 C1 修改衍生、非商业研究）。

---

## v0.12.0 · 2026-12-31

新增 **BirdEye 鸟眼模型选择器**（`mods/BirdEye.mod`），建立在现有 FocusBracket / DblExp 之上，不改它们。

- 新的 SMOD v2 模组：`MENU → Mods → 鸟眼模型 → 识别模型`，原生子菜单可选 `v3公开蒸馏（默认）/ v2公开蒸馏 / C1旧版 / v1实验 / 原厂动物`。
- 至少需要把四个 `models/*.bin` 放到 `SD:/BirdEye/`（mod 仅 3,484 B，不内嵌 1.07MB 权重）。mod 通过 Fsys 读取 SD、写入临时 tmpfs，再 bind mount 到 `/usr/sabin/sa_aed.bin`；选择原厂时只解除覆盖，不分发原厂文件，不写 Flash。
- 鸟眼模型下菜单「拍摄主体检测 → 动物」运行期显示为「鸟类」（修改 im.elf 已映射的 `string_simplifiedchinese_f.uxc`）；原厂选项恢复「动物」。此修改只存在于 RAM。
- 模型：v3/v2 为公开数据微调；C1 为旧版 A7C 移植；v1 为实验版（负例容易过自信，不推荐）。默认 v3。公开数据留出结果：CUB test 平均误差 C1 3.362 → v3 3.120 网格；BirdGaze eBird val 10.43 → 7.71；eBird test 10.68 → 8.12。用户曾反馈 v3 上机“比之前准了”，未做量化相机 A/B。选择不跨重启记忆（回默认 v3）。
- **来源：** 初始 C1 与 Stage74 架构来自 [3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye)；训练标注来自 BirdGaze_v2（[Tomas-Fitas-Santos/Bird_HKE](https://github.com/Tomas-Fitas-Santos/Bird_HKE)，Zenodo DOI 10.5281/zenodo.20241043）与 CUB-200-2011。权重为修改衍生作品，按上游《A7R3A 研究非商业许可 v1.0》提供，**仅限非商业研究**；详见 [docs/bird-eye.md](docs/bird-eye.md) 与 [models/README.md](models/README.md)。
- 文件：`BirdEye.mod` 3,484 B，SHA-256 `1ce11c7b1ff7ae280646ee8760fa4899150e4960b712674772f87681da0b9e51`；模型哈希见 `checksums.sha256`。

> 状态：v3 权重的鸟眼效果已在相机上人工对比；但这个 SD 多模型选择 mod 为 2026-12-31 新构建，尚未完成重启后的完整实机验证。原厂 FocusBracket / DblExp 文件未改动。

---

## v0.11.14 · 2026-12-23

首个公开发布包，包含 **闭环对焦包围 FocusBracket** 与 **双重曝光 DblExp** 两款 A7C 机内模组。

> 注意：FocusBracket 是 **闭环对焦包围**（每步用 `FocusDist` 实时反馈），不是按预设步数盲走的普通对焦包围。Mods 菜单里的显示名仍是「对焦包围」。

### 闭环对焦包围 FocusBracket

- **修复「拍完第一张，第二张就找不到焦点位置失败」**：实测相机写卡期间会静默丢弃对焦脉冲；现在对“没变化”耐心重试（最多 8 次，约 25 秒）才判定限位，`FocusDist` 稳定窗口提高到 500 ms，读失败自动重试。此前会误判限位并在第二/第三张 abort。
- **homing 更可靠**：每发 `-7` 都等 `FocusDist` 变化并稳定；`0x03E80000`（∞/无效哨兵）不再被当成近端；连续确认无变化才认近端。
- **自动切 MF 修复**：直接读取 `FocusMode`（model 11 / info 14），修复 AF 模式下读不到 FocusDist 而不发切换键的问题。
- **OFF→ON 重启修复**：每个包围 worker 线程创建后 `pthread_detach`（原来反复启动会泄漏线程栈）；teardown 真正释放 195 个 widget + ticker；teardown 前若还有 worker 先停止并等待；重新 attach 时重置触摸/按压状态。
- **取消后再点「打开」出现旧浮层修复**：mod 构建里 `draw()` 不再把遗留的滤镜列表控件画回图层。
- Mods 菜单显示名统一中文：**对焦包围**（功能为闭环对焦包围）。

### 双重曝光 DblExp

- **回放可放大**：合成主图由 1616×1080 2× 双线性上采样到 **3232×2160（约 7MP）** 重新编码；screenNail/缩略图保持原尺寸。失败自动回退 1616×1080。
- 保留 v0.11.12 的同步 `VdfIf::update_osd` 残影补绘：不闪屏、不盖原厂 HUD。
- **OFF→ON 生命周期/内存修复**（与 FocusBracket 同一套 UI 公共代码），mod 名称 **机内双曝**。

### 其它

- Mods 列表全部中文名：对焦包围 / 机内双曝 / 构图裁切 / 滤镜选择 / 菜单全触摸 / 十比特 422 / 屏幕校色 / 快门音效。
- 文档附带 **FocusBracket 菜单样式**示意图：第 0 页闭环范围、第 1 页高级/原生步进、设置起点子页（按 v0.11.14 实际代码坐标/颜色/文案渲染，非真机截图）。
- 固件/框架：仅 **Sony ILCE-7C FW 2.00** + MLV2 模组管理器。

### 文件校验

| Mod | 大小 | SHA-256 |
| --- | --- | --- |
| FocusBracket.mod | 38,852 B | `09be0521526416953585584d2d06e41eab887dc2f6eb53d0ac2a2eb0baa27add` |
| DblExp.mod | 30,984 B | `d6a54bdf11ddf31ab073970569dd65ab44c61281fa72c4699557ca695b1f77b1` |

---

## 更早版本（摘要）

| 版本 | 日期 | 要点 |
| --- | --- | --- |
| v0.11.13 | 2026-12-23 | 闭环对焦包围丢脉冲重试、稳定窗 500 ms、读重试、homing 不认 ∞、自动切 MF 直读 FocusMode |
| v0.11.12 | 2026-12-21 | 双曝同步 `VdfIf::update_osd` 补绘（不闪），修复 v0.11.9–11 重启（代码页保持 RWX） |
| v0.11.8 | 2026-12-21 | 修 `fb_wait_fd_settle` 返回值极性误判；失败不硬拍 |
| v0.11.7 | 2026-12-20 | 目标 x100 等距、容差 0.80 点 |
| v0.11.6 | 2026-12-20 | 手动设置起点/终点透明子页 |
| v0.11.3 | 2026-12-20 | `FocusDist` 轮询等变化+稳定，修延迟假限位 |
| v0.11.0 | 2026-12-20 | FocusBracket 闭环 FocusDist 范围版 + 原生步进高级页 |
| v0.10.78–84 | 2026-12-18 | DblExp 改原生 `MprIf::WriteStill` 机内合成；5 模式 / 40% 残影 / 缩略图修复 |
| v0.10.x | 2026-12-13 | DblExp 早期原型（JPEG、滤色/残影叠加、入库验证） |
