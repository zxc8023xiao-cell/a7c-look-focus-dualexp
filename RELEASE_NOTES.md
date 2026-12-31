# 版本说明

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
