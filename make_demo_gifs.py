# -*- coding: utf-8 -*-
"""生成两个工具的使用方法演示 GIF。"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
W, H = 640, 420
FONT = r"C:\Windows\Fonts\msyh.ttc"
FONT_BD = r"C:\Windows\Fonts\msyhbd.ttc"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BD if bold else FONT
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def rounded(draw: ImageDraw.ImageDraw, box, fill, radius=16):
    draw.rounded_rectangle(box, radius=radius, fill=fill)


def step_badge(draw, n: int, x: int, y: int, color: str):
    draw.ellipse((x, y, x + 36, y + 36), fill=color)
    draw.text((x + 11, y + 5), str(n), font=font(18, True), fill="#ffffff")


def caption_bar(img: Image.Image, text: str, color: str):
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, H - 52, W, H), fill="#111827")
    draw.rectangle((0, H - 52, 8, H), fill=color)
    draw.text((20, H - 38), text, font=font(18, True), fill="#f8fafc")


def make_stamp_frames() -> list[Image.Image]:
    frames = []
    orange = "#e8873a"

    # 1 打开 PDF
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    rounded(d, (24, 24, W - 24, H - 68), "#ffffff", 18)
    d.rectangle((24, 24, W - 24, 78), fill="#1a2420")
    d.text((40, 38), "PDF 盖章工具", font=font(18, True), fill="#eef4f0")
    rounded(d, (40, 40, 150, 66), orange, 8)
    d.text((52, 44), "打开 PDF", font=font(13, True), fill="#1a1208")
    # fake page
    rounded(d, (80, 100, W - 80, H - 90), "#e8ece9", 8)
    d.text((110, 140), "合同.pdf 预览", font=font(16), fill="#6b7785")
    d.text((110, 180), "甲方：……", font=font(14), fill="#9aa3ad")
    d.text((110, 210), "乙方：……", font=font(14), fill="#9aa3ad")
    step_badge(d, 1, 40, 100, orange)
    caption_bar(img, "① 打开要盖章的 PDF", orange)
    frames.append(img)

    # 2 拖动公章
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    rounded(d, (24, 24, W - 24, H - 68), "#ffffff", 18)
    d.rectangle((24, 24, W - 24, 78), fill="#1a2420")
    d.text((40, 38), "PDF 盖章工具", font=font(18, True), fill="#eef4f0")
    rounded(d, (80, 100, W - 80, H - 90), "#e8ece9", 8)
    d.text((110, 140), "合同正文区域……", font=font(14), fill="#9aa3ad")
    # seal
    cx, cy = 430, 250
    d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline="#c45c5c", width=4)
    d.text((cx - 28, cy - 10), "专用章", font=font(14, True), fill="#c45c5c")
    # arrow hint
    d.line((300, 200, 380, 230), fill=orange, width=3)
    d.polygon([(380, 230), (360, 220), (368, 244)], fill=orange)
    step_badge(d, 2, 40, 100, orange)
    caption_bar(img, "② 拖动公章到目标位置（可调大小）", orange)
    frames.append(img)

    # 3 导出
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    rounded(d, (24, 24, W - 24, H - 68), "#ffffff", 18)
    d.rectangle((24, 24, W - 24, 78), fill="#1a2420")
    d.text((40, 38), "PDF 盖章工具", font=font(18, True), fill="#eef4f0")
    rounded(d, (W - 180, 40, W - 40, 66), "#3d9b7a", 8)
    d.text((W - 168, 44), "导出盖章 PDF", font=font(13, True), fill="#ffffff")
    rounded(d, (80, 100, W - 80, H - 90), "#e8ece9", 8)
    cx, cy = 430, 250
    d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline="#c45c5c", width=4)
    d.text((cx - 28, cy - 10), "专用章", font=font(14, True), fill="#c45c5c")
    # success
    rounded(d, (180, 160, 460, 230), "#e8f5f0", 12)
    d.text((230, 182), "已导出盖章 PDF ✓", font=font(18, True), fill="#1a7f4b")
    step_badge(d, 3, 40, 100, orange)
    caption_bar(img, "③ 导出盖章 PDF（不改原文件）", orange)
    frames.append(img)

    return frames


def make_price_frames() -> list[Image.Image]:
    frames = []
    blue = "#3b82c4"

    def chrome(d, title_right="今年待填 Excel"):
        rounded(d, (24, 24, W - 24, H - 68), "#ffffff", 18)
        d.rectangle((24, 24, W - 24, 70), fill="#1f2a37")
        d.text((40, 36), "价格参照填写", font=font(16, True), fill="#eef4f0")
        # two panes
        rounded(d, (40, 86, 310, H - 90), "#f7f9fc", 10)
        rounded(d, (330, 86, W - 40, H - 90), "#f7f9fc", 10)
        d.text((52, 96), "左侧 · 去年参照", font=font(12, True), fill="#6b7785")
        d.text((342, 96), f"右侧 · {title_right}", font=font(12, True), fill="#6b7785")

    def row(d, x, y, name, price, selected=False, fill_bg="#ffffff"):
        box = (x, y, x + 250, y + 28)
        rounded(d, box, "#dbeafe" if selected else fill_bg, 6)
        d.text((x + 8, y + 5), name, font=font(12), fill="#1f2a37")
        d.text((x + 190, y + 5), price, font=font(12, True), fill="#1f2a37")

    # 1 载入两侧
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    chrome(d)
    for i, (n, p) in enumerate([("扭矩扳子", "100"), ("压力表", "12"), ("千分尺", "15")]):
        row(d, 52, 130 + i * 34, n, p)
        row(d, 342, 130 + i * 34, n, "—")
    d.text((70, 250), "拖入参照文件", font=font(12), fill=blue)
    d.text((360, 250), "拖入待填表", font=font(12), fill=blue)
    step_badge(d, 1, 48, 300, blue)
    caption_bar(img, "① 左放去年参照，右放今年待填 Excel", blue)
    frames.append(img)

    # 2 选右行筛左
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    chrome(d)
    row(d, 52, 130, "扭矩扳子", "100", selected=True)
    row(d, 52, 164, "压力表", "12")
    row(d, 342, 130, "扭矩扳子", "—", selected=True)
    row(d, 342, 164, "压力表", "—")
    rounded(d, (342, 230, 580, 270), "#e8f1ff", 8)
    d.text((354, 240), "已按名称筛选左侧", font=font(12, True), fill=blue)
    step_badge(d, 2, 48, 300, blue)
    caption_bar(img, "② 点选右侧一行 → 左侧按名称筛选", blue)
    frames.append(img)

    # 3 填入单价
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    chrome(d)
    row(d, 52, 130, "扭矩扳子", "100", selected=True)
    row(d, 342, 130, "扭矩扳子", "70", selected=True)
    rounded(d, (200, 220, 440, 268), blue, 10)
    d.text((228, 232), "填入右侧（×0.7）", font=font(14, True), fill="#ffffff")
    step_badge(d, 3, 48, 300, blue)
    caption_bar(img, "③ 选左侧参照行 → 一键填入（可打折）", blue)
    frames.append(img)

    # 4 导出
    img = Image.new("RGB", (W, H), "#f3f5f7")
    d = ImageDraw.Draw(img)
    chrome(d, "已填单价")
    row(d, 342, 130, "扭矩扳子", "70")
    row(d, 342, 164, "压力表", "8.4")
    rounded(d, (400, 36, 600, 60), "#1f6feb", 8)
    d.text((420, 40), "导出右侧文件", font=font(12, True), fill="#ffffff")
    rounded(d, (160, 200, 480, 270), "#e8f5f0", 12)
    d.text((200, 214), "已导出 .xls / .xlsx ✓", font=font(16, True), fill="#1a7f4b")
    d.text((210, 242), "并打开所在文件夹", font=font(13), fill="#3d6b55")
    step_badge(d, 4, 48, 300, blue)
    caption_bar(img, "④ 导出右侧文件（格式与导入一致）", blue)
    frames.append(img)

    return frames


def save_gif(frames: list[Image.Image], path: Path, duration: int = 1600):
    frames[0].save(
        path,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=0,
        optimize=False,
    )
    print("wrote", path, path.stat().st_size)


def main():
    stamp = make_stamp_frames()
    price = make_price_frames()
    save_gif(stamp, OUT / "demo-pdf-stamp.gif")
    save_gif(price, OUT / "demo-price-fill.gif")


if __name__ == "__main__":
    main()
