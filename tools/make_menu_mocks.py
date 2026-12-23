# -*- coding: utf-8 -*-
"""Render UI mockups of the FocusBracket v0.11.14 menus.

The geometry, colors and strings mirror draw_bracket()/draw_fb_setting() in
v2-build/src/look_ui.c (640x480 camera screen).  These are code-accurate
visual mockups, NOT real camera screenshots.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
ASSETS = ROOT / "assets"
FONT = r"C:\Windows\Fonts\msyh.ttc"
FONT_B = r"C:\Windows\Fonts\msyhbd.ttc"

W, H = 640, 480
DIM = (5, 8, 12, 36)          # C_FB_DIM
CELL = (16, 20, 28, 96)       # C_FB_CELL
GREEN = (63, 163, 91, 255)    # C_MOD_GREEN
WHITE = (248, 250, 252, 255)
SUB = (190, 202, 214, 235)


def cover_rgba(path, w, h):
    im = Image.open(path).convert("RGB")
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h)).convert("RGBA")


def overlay_rect(im, box, rgba):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle(box, fill=tuple(rgba))
    return Image.alpha_composite(im, layer)


def text_fit(draw, text, max_w, size, bold=False):
    fp = FONT_B if bold else FONT
    while size > 10:
        f = ImageFont.truetype(fp, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return ImageFont.truetype(fp, 10)


def draw_text_left(im, xy, text, max_w, size, fill=WHITE, bold=False):
    d = ImageDraw.Draw(im)
    f = text_fit(d, text, max_w, size, bold)
    d.text((xy[0], xy[1]), text, font=f, fill=fill, anchor="lt")


def draw_text_center(im, box, text, size, fill=WHITE, bold=False):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(im)
    f = text_fit(d, text, x1 - x0 - 16, size, bold)
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((x0 + (x1 - x0 - tw) / 2 - bb[0], y0 + (y1 - y0 - th) / 2 - bb[1]),
           text, font=f, fill=fill)


def bracket_screen(photo, page=0):
    im = overlay_rect(photo.copy(), (0, 0, W, H), DIM)
    im = overlay_rect(im, (24, 54, 24 + 56 - 1, 54 + 3 - 1), GREEN)
    if page == 0:
        title = "闭环范围 · FD 303mm · 位置 37.95 · MF"
        rows = [
            "起始位置        0",
            "结束位置        60",
            "张数            5",
            "拍摄前延时      2 秒",
            "设置起点…（手动对焦）",
            "设置终点…（手动对焦）",
        ]
        acts = ["开始范围包围", "取消", "下一页：高级 >"]
        hint = "点左右半区改值 · 点设置起点/终点进入透明手动设置页"
    else:
        title = "原生步进 · FD 303mm · 位置 37.95 · MF"
        rows = [
            "步进档位        7 / 10",
            "包围顺序        0→+(向远)",
            "稳定延时        300 ms",
            "自动切 MF       开",
            "快门方式        S1/S2按键",
            "单步测试  近< ─ >远",
        ]
        acts = ["开始步进包围", "取消", "< 返回闭环范围"]
        hint = "点左右半区改值 · 单步测试：左半区=近 右半区=远"
    draw_text_left(im, (92, 17), title, 528, 19, WHITE)
    for i, s in enumerate(rows):
        cc, rr = i & 1, i >> 1
        x = 20 + cc * 312
        y = 82 + rr * 78
        im = overlay_rect(im, (x, y, x + 300 - 1, y + 66 - 1), CELL)
        draw_text_left(im, (x + 12, y + 22), s, 276, 20, WHITE)
    im = overlay_rect(im, (20, 332, 20 + 200 - 1, 332 + 64 - 1), GREEN)
    draw_text_center(im, (20, 332, 220, 396), acts[0], 21, WHITE, True)
    im = overlay_rect(im, (232, 332, 232 + 190 - 1, 332 + 64 - 1), CELL)
    draw_text_center(im, (232, 332, 422, 396), acts[1], 21, WHITE)
    im = overlay_rect(im, (434, 332, 434 + 186 - 1, 332 + 64 - 1), CELL)
    draw_text_center(im, (434, 332, 620, 396), acts[2], 18, WHITE)
    draw_text_left(im, (24, 416), hint, 592, 17, SUB)
    return im.convert("RGB")


def setting_screen(photo, is_start=True):
    im = overlay_rect(photo.copy(), (0, 0, W, H), DIM)
    im = overlay_rect(im, (24, 58, 24 + 56 - 1, 58 + 3 - 1), GREEN)
    draw_text_left(im, (24, 19), "设置起点 · 手动对焦" if is_start else "设置终点 · 手动对焦", 592, 25, WHITE, True)
    im = overlay_rect(im, (40, 104, 40 + 560 - 1, 104 + 112 - 1), CELL)
    draw_text_left(im, (60, 145), "当前 FocusDist 303 mm  ·  位置 37.95  ·  MF", 520, 22, WHITE)
    draw_text_left(im, (40, 260),
                   "请转动对焦环调到起点，画面确认后按 OK 记录" if is_start
                   else "请转动对焦环调到终点，画面确认后按 OK 记录", 560, 20, SUB)
    im = overlay_rect(im, (20, 356, 20 + 300 - 1, 356 + 80 - 1), GREEN)
    draw_text_center(im, (20, 356, 320, 436), "OK：记录为起点" if is_start else "OK：记录为终点", 23, WHITE, True)
    im = overlay_rect(im, (332, 356, 332 + 288 - 1, 356 + 80 - 1), CELL)
    draw_text_center(im, (332, 356, 620, 436), "取消返回", 23, WHITE)
    draw_text_left(im, (24, 447), "手动对焦看画面 · 绿色 OK 记录并返回 · 取消不记录", 592, 16, SUB)
    return im.convert("RGB")


def main():
    photo = cover_rgba(SAMPLES / "DSC07948-bracket-start.JPG", W, H)
    page0 = bracket_screen(photo, 0)
    page1 = bracket_screen(photo, 1)
    setting = setting_screen(photo, True)

    page0.save(ASSETS / "ui-focusbracket-page0.png")
    page1.save(ASSETS / "ui-focusbracket-advanced.png")
    setting.save(ASSETS / "ui-focusbracket-setting.png")

    margin, gap, top = 24, 24, 96
    canvas = Image.new("RGB", (margin * 2 + W * 3 + gap * 2, top + H + 62), (13, 16, 22))
    d = ImageDraw.Draw(canvas)
    d.text((margin, 16), "FocusBracket 闭环对焦包围 · 菜单样式 v0.11.14", font=ImageFont.truetype(FONT_B, 28), fill=(245, 247, 250))
    d.text((margin, 56), "640×480 半透明浮层 · 按实际代码坐标/颜色/文案渲染的示意图（非真机截图）",
           font=ImageFont.truetype(FONT, 17), fill=(150, 170, 190))
    for i, (im, lab) in enumerate([
        (page0, "第 0 页 · 闭环范围（摄影参数）"),
        (page1, "第 1 页 · 高级 / 原生步进"),
        (setting, "设置起点 · 手动对焦子页"),
    ]):
        x = margin + i * (W + gap)
        canvas.paste(im, (x, top))
        d.rectangle([x - 1, top - 1, x + W, top + H], outline=(55, 65, 82), width=1)
        d.text((x, top + H + 12), lab, font=ImageFont.truetype(FONT_B, 19), fill=(170, 226, 185))
    out = ASSETS / "ui-focusbracket-menus.png"
    canvas.save(out, "PNG", optimize=True)
    print(out.name, canvas.size, out.stat().st_size)
    for n in ("ui-focusbracket-page0.png", "ui-focusbracket-advanced.png", "ui-focusbracket-setting.png"):
        print(n, (ASSETS / n).stat().st_size)


if __name__ == "__main__":
    main()
