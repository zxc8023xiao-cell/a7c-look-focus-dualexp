# 实拍样张

全部为本项目在 **Sony ILCE-7C（FW 2.00）** 上的实拍/实际输出文件，保留原文件名和原始 EXIF。

## 闭环对焦包围 · FocusBracket

| 文件 | 原始文件名 | 尺寸 | 说明 |
| --- | --- | --- | --- |
| [`DSC07948-bracket-start.JPG`](DSC07948-bracket-start.JPG) | `DSC07948.JPG` | 6000×4000 | **包围起点**：对焦在近处 —— 前景的充电宝清晰，背景的 USB 接收器虚化 |
| [`DSC07952-bracket-end.JPG`](DSC07952-bracket-end.JPG) | `DSC07952.JPG` | 6000×4000 | **包围终点**：对焦在远处 —— 背景的 USB 接收器清晰，前景的充电宝虚化 |
| [`focus-stacked-composite.png`](focus-stacked-composite.png) | `未标题-1.png` | 6000×4003 | **景深合成**：用整组闭环对焦包围照片（含起、终点）后期合成，前后景都清晰 |

- 相机：Sony ILCE-7C，FW 2.00
- 镜头：E 28-200mm F2.8-5.6 A071 @ 28mm（来自原片 EXIF）
- 起点曝光：f/3.5 · 0.8 s · ISO 50；终点曝光：f/3.5 · 1.6 s · ISO 50
- 后期：包围各张用景深合成软件对齐/融合；样张里的 ③ 仅用于展示包围效果
- 缩小的 README 预览图在 `assets/`（`focus-bracket-comparison.jpg` 等）

## 双重曝光 · DblExp

| 文件 | 原始文件名 | 尺寸 | 说明 |
| --- | --- | --- | --- |
| [`DSC07930-double-exposure.JPG`](DSC07930-double-exposure.JPG) | `DSC07930.JPG` | 1616×1080 | **机内直出**的双重曝光合成图（对屏幕翻拍测试：花朵 + 人物面部叠合，滤色模式） |

- 这张样片来自 **v0.11.14 之前的版本**，所以尺寸是当时的 1616×1080；
  v0.11.14 起机内合成的主图提升到 3232×2160（由 1616×1080 screenNail 2× 上采样），可正常回放放大。
- 文件为相机原厂 `WriteStill` 写卡产物（MPO，带原厂 EXIF 与 screenNail 第二帧）。

## 原始 SHA-256

```
592d32282d18df499f641bf3e84eb9c443c7ce5f61d26fc13e9b3b28339cfa13  samples/DSC07930-double-exposure.JPG
4677e78629267a34d1454f9404575abf346f4e744b521db9159ac24bb2b81899  samples/DSC07948-bracket-start.JPG
c1ec6567e09cf962f593ed9f1b73664f11c9f464c25a3fdf0d433b6e097b9064  samples/DSC07952-bracket-end.JPG
28e0c598b4ed599a05947aa778c598d644216007ae1533caf7cdc6a1137f99ee  samples/focus-stacked-composite.png
```
