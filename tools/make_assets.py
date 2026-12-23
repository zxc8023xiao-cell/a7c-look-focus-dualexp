# -*- coding: utf-8 -*-
"""Build lightweight README assets from the full-resolution samples."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)


def save_jpg(im, name, width, q=86):
    w, h = im.size
    if w > width:
        im = im.resize((width, round(h * width / w)), Image.LANCZOS)
    if im.mode != "RGB":
        bg = Image.new("RGB", im.size, (0, 0, 0))
        bg.paste(im, mask=im.split()[-1] if im.mode == "RGBA" else None)
        im = bg
    out = ASSETS / name
    im.save(out, "JPEG", quality=q, optimize=True)
    print(out.name, im.size, out.stat().st_size)


def font(size, bold=False):
    name = "msyhbd.ttc" if bold else "msyh.ttc"
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / name), size)


def make_comparison():
    names = [
        ("DSC07948-bracket-start.JPG", "① 起点 · 近处合焦", "前景充电宝清晰，远处 USB 接收器虚化"),
        ("DSC07952-bracket-end.JPG", "② 终点 · 远处合焦", "背景 USB 接收器清晰，前景充电宝虚化"),
        ("focus-stacked-composite.png", "③ 景深合成", "多张包围后期合成，前后景都清晰"),
    ]
    pw, ph = 560, 373          # image panel (3:2)
    pad, top, cap, sub, gap = 22, 86, 52, 34, 18
    W = pad * 2 + pw * 3 + gap * 2
    H = top + ph + cap + sub + pad
    bg = (13, 16, 22)
    canvas = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(canvas)
    d.text((pad, 16), "FocusBracket · 闭环对焦包围", font=font(38, True), fill=(245, 247, 252))
    d.text((W - pad - 320, 30), "Sony ILCE-7C  |  FW 2.00", font=font(19), fill=(140, 160, 180))
    for i, (fn, title, note) in enumerate(names):
        x = pad + i * (pw + gap)
        im = Image.open(SAMPLES / fn).convert("RGB").resize((pw, ph), Image.LANCZOS)
        canvas.paste(im, (x, top))
        d.rectangle([x, top, x + pw - 1, top + ph - 1], outline=(55, 65, 82), width=1)
        d.text((x, top + ph + 9), title, font=font(26, True), fill=(240, 244, 250))
        d.text((x, top + ph + 45), note, font=font(18), fill=(150, 170, 190))
    out = ASSETS / "focus-bracket-comparison.jpg"
    canvas.save(out, "JPEG", quality=88, optimize=True)
    print(out.name, canvas.size, out.stat().st_size)


im = Image.open(SAMPLES / "DSC07930-double-exposure.JPG")
save_jpg(im, "double-exposure.jpg", 1500, q=88)

for fn, out in [
    ("DSC07948-bracket-start.JPG", "focus-bracket-start.jpg"),
    ("DSC07952-bracket-end.JPG", "focus-bracket-end.jpg"),
    ("focus-stacked-composite.png", "focus-bracket-stacked.jpg"),
]:
    save_jpg(Image.open(SAMPLES / fn), out, 1200, q=85)

make_comparison()
