#!/usr/bin/env python3
"""Render the NERV terminal layout mockup + home-screen small widget mockup (Pillow only)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent
FRAMES = ROOT / "frames"
MINI = ROOT / "mini"

SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
MONO = "/usr/share/fonts/pickle-hwp/NotoSansMonoCJKkr-Regular.ttf"
MONO_LATIN = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"

BG = (7, 6, 12)
PANEL = (18, 14, 30)
PANEL2 = (14, 11, 24)
BORDER = (62, 46, 104)
BORDER_DIM = (42, 32, 74)
PURPLE = (169, 123, 255)
PURPLE_DIM = (140, 120, 190)
GREEN = (88, 255, 122)
GREEN_DIM = (46, 160, 82)
GREEN_DARK = (22, 58, 34)
TEXT = (238, 234, 255)
RED = (255, 62, 62)
AMBER = (255, 179, 71)


def font(path, size):
    return ImageFont.truetype(path, size)


def tracked(draw, xy, text, fnt, fill, tracking=0, anchor="la"):
    """Draw text with letter spacing."""
    x, y = xy
    if anchor == "ra":
        w = sum(draw.textlength(ch, font=fnt) + tracking for ch in text) - tracking
        x -= w
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking


def grid_bg(w, h, step=64, alpha=10):
    img = Image.new("RGB", (w, h), BG)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=(120, 90, 220, alpha), width=1)
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=(120, 90, 220, alpha), width=1)
    img.paste(ov, (0, 0), ov)
    return img


def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
    return m


def scanlines(img, step=4, alpha=26):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(0, img.height, step):
        d.line([(0, y), (img.width, y)], fill=(0, 0, 0, alpha), width=1)
    img.paste(ov, (0, 0), ov)


def block_bar(draw, x, y, n, filled, bw=22, bh=30, gap=6):
    for i in range(n):
        col = GREEN if i < filled else (46, 34, 78)
        draw.rectangle([x + i * (bw + gap), y, x + i * (bw + gap) + bw, y + bh], fill=col)


def icon_speech(d, x, y, c):
    d.rounded_rectangle([x + 6, y, x + 66, y + 44], radius=8, outline=c, width=4)
    d.polygon([(x + 16, y + 44), (x + 34, y + 44), (x + 14, y + 62)], fill=c)
    d.line([(x + 18, y + 16), (x + 54, y + 16)], fill=c, width=4)
    d.line([(x + 18, y + 28), (x + 42, y + 28)], fill=c, width=4)


def icon_heart(d, x, y, c):
    d.ellipse([x + 2, y + 4, x + 36, y + 38], outline=c, width=4)
    d.ellipse([x + 30, y + 4, x + 64, y + 38], outline=c, width=4)
    d.polygon([(x + 5, y + 30), (x + 33, y + 60), (x + 61, y + 30)], fill=BG)
    d.line([(x + 6, y + 31), (x + 33, y + 60)], fill=c, width=4)
    d.line([(x + 60, y + 31), (x + 33, y + 60)], fill=c, width=4)


def icon_star(d, x, y, c):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = 30 if i % 2 == 0 else 13
        pts.append((x + 34 + r * math.cos(ang), y + 32 + r * math.sin(ang)))
    d.line(pts + [pts[0]], fill=c, width=4)


def icon_weather(d, x, y, c):
    d.ellipse([x + 2, y + 4, x + 30, y + 32], outline=c, width=4)
    d.rounded_rectangle([x + 18, y + 22, x + 66, y + 48], radius=12, fill=BG, outline=c, width=4)
    d.rectangle([x + 26, y + 22, x + 52, y + 46], fill=BG)
    for dy in (0, 8):
        for i in range(3):
            d.line([(x + 16 + i * 16 + (dy // 8) * 6, y + 52), (x + 12 + i * 16 + (dy // 8) * 6, y + 60 + dy // 2)], fill=c, width=3)


def icon_calendar(d, x, y, c):
    d.rounded_rectangle([x + 4, y + 8, x + 64, y + 58], radius=6, outline=c, width=4)
    d.line([(x + 4, y + 22), (x + 64, y + 22)], fill=c, width=4)
    d.line([(x + 18, y + 2), (x + 18, y + 14)], fill=c, width=4)
    d.line([(x + 50, y + 2), (x + 50, y + 14)], fill=c, width=4)
    for ix in range(3):
        for iy in range(2):
            d.rectangle([x + 14 + ix * 16, y + 30 + iy * 12, x + 22 + ix * 16, y + 36 + iy * 12], fill=c)


def build_terminal():
    W, H = 1080, 2400
    img = grid_bg(W, H, 60, 9)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- status bar ----
    d.text((44, 20), "20:36", font=font(MONO_LATIN, 30), fill=TEXT)
    # signal + battery
    for i in range(4):
        d.rectangle([860 + i * 12, 44 - i * 6, 866 + i * 12, 50], fill=TEXT)
    d.line([(910, 30), (922, 22)], fill=TEXT, width=3)
    d.arc([918, 24, 950, 52], -55, 55, fill=TEXT, width=3)
    d.rounded_rectangle([960, 26, 1010, 46], radius=4, outline=TEXT, width=2)
    d.rectangle([962, 28, 1000, 44], fill=GREEN)
    d.rectangle([1010, 32, 1014, 40], fill=TEXT)

    # ---- header ----
    # NERV glow
    g = Image.new("RGBA", (420, 150), (0, 0, 0, 0))
    ImageDraw.Draw(g).text((6, 6), "NERV", font=font(SANS, 104), fill=(255, 122, 229, 255), stroke_width=2, stroke_fill=(255, 200, 245, 255))
    glow = g.filter(ImageFilter.GaussianBlur(14))
    img.paste(glow, (30, 74), glow)
    # shear to italic look
    w, h = 420, 150
    it = g.resize((w, h))
    shifted = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    src = it.load()
    dst = shifted.load()
    for y in range(h):
        off = int((h - y) * 0.16)
        for x in range(w):
            if 0 <= x + off < w:
                dst[x + off, y] = src[x, y]
    img.paste(shifted, (40, 78), shifted)
    tracked(d, (64, 196), "EVA-02 · ASUKA TERMINAL", font(MONO, 22), PURPLE_DIM, 3)

    # clock box
    d.rounded_rectangle([592, 96, 900, 190], radius=4, outline=(70, 160, 100), width=2)
    d.text((612, 104), "20:36", font=font(MONO_LATIN, 66), fill=GREEN)
    d.text((814, 122), ":09", font=font(MONO_LATIN, 38), fill=TEXT)
    d.rounded_rectangle([912, 96, 1000, 190], radius=4, outline=BORDER, width=2)
    # refresh icon (arc + arrow head), avoids missing unicode glyph box
    d.arc([930, 116, 982, 168], start=35, end=310, fill=GREEN, width=5)
    d.polygon([(982, 114), (982, 142), (958, 126)], fill=GREEN)
    d.text((706, 200), "12월 21일 월요일", font=font(SANS, 28), fill=PURPLE_DIM)

    # ---- AVATAR WINDOW panel ----
    d.rounded_rectangle([40, 250, 1040, 1420], radius=4, fill=PANEL, outline=BORDER, width=2)
    tracked(d, (64, 270), "AVATAR WINDOW", font(MONO, 40), TEXT, 2)
    tracked(d, (66, 326), "EVA-02 PILOT · 아스카 랑", font(MONO, 22), PURPLE_DIM, 1)
    # signal box
    d.rounded_rectangle([706, 264, 1014, 350], radius=3, fill=(7, 16, 11), outline=(70, 220, 110), width=2)
    d.ellipse([724, 286, 742, 304], fill=GREEN)
    tracked(d, (752, 276), "SIGNAL STABLE", font(MONO, 24), GREEN, 1)
    tracked(d, (752, 310), "통신안정", font(MONO, 24), GREEN, 2)

    # avatar artwork 5:4
    ax, ay, aw = 62, 372, 956
    ah = round(aw * 895 / 1120)
    art = Image.open(FRAMES / "01-base-idle.png").convert("RGB").resize((aw, ah), Image.Resampling.LANCZOS)
    scanlines(art, 5, 18)
    img.paste(art, (ax, ay))
    # corner brackets
    b = 54
    for (cx, cy, sx, sy) in [(ax + 14, ay + 14, 1, 1), (ax + aw - 14, ay + 14, -1, 1), (ax + 14, ay + ah - 14, 1, -1), (ax + aw - 14, ay + ah - 14, -1, -1)]:
        d.line([(cx, cy), (cx + sx * b, cy)], fill=GREEN, width=4)
        d.line([(cx, cy), (cx, cy + sy * b)], fill=GREEN, width=4)
    # CAM label
    d.rounded_rectangle([ax + 34, ay + 30, ax + 430, ay + 82], radius=3, fill=(4, 8, 8, 190))
    d.ellipse([ax + 50, ay + 48, ax + 66, ay + 64], fill=RED)
    tracked(d, (ax + 78, ay + 40), "CAM_02 · ENTRY PLUG", font(MONO, 24), GREEN, 1)
    # TOUCH tag
    d.rounded_rectangle([ax + aw - 138, ay + ah - 70, ax + aw - 34, ay + ah - 28], radius=3, fill=(4, 8, 8, 180), outline=(60, 140, 90), width=1)
    tracked(d, (ax + aw - 126, ay + ah - 62), "TOUCH", font(MONO, 20), GREEN_DIM, 2)

    # subtitle strip
    sy = ay + ah + 22
    d.ellipse([68, sy + 10, 84, sy + 26], fill=PURPLE)
    tracked(d, (94, sy + 2), "ASUKA", font(MONO, 24), PURPLE, 1)
    d.text((70, sy + 44), "어깨 펴. 그 자세로 있으면 나까지", font=font(SANS, 38), fill=TEXT)
    d.text((70, sy + 98), "지루하잖아.", font=font(SANS, 38), fill=TEXT)
    d.rectangle([70 + 232, sy + 102, 70 + 252, sy + 144], fill=GREEN)  # cursor block

    # ---- weather / next row ----
    wy = 1444
    d.rounded_rectangle([40, wy, 528, wy + 196], radius=4, fill=PANEL2, outline=BORDER_DIM, width=2)
    tracked(d, (64, wy + 20), "WEATHER · 서울 날씨", font(MONO, 22), PURPLE_DIM, 1)
    d.text((64, wy + 58), "-2°C · 맑음", font=font(SANS, 46), fill=TEXT)
    d.text((64, wy + 128), "최고 — · 최저 -7° · 강수 1%", font=font(SANS, 22), fill=PURPLE_DIM)

    d.rounded_rectangle([552, wy, 1040, wy + 196], radius=4, fill=PANEL2, outline=BORDER_DIM, width=2)
    tracked(d, (576, wy + 20), "NEXT · 다음 일정", font(MONO, 22), PURPLE_DIM, 1)
    d.text((576, wy + 58), "일정 없음", font=font(SANS, 46), fill=TEXT)
    d.text((576, wy + 128), "오늘은 비워둔 하루", font=font(SANS, 22), fill=PURPLE_DIM)

    # ---- sync rate row ----
    ry = wy + 216
    d.rounded_rectangle([40, ry, 1040, ry + 190], radius=4, fill=PANEL2, outline=BORDER_DIM, width=2)
    tracked(d, (64, ry + 20), "SYNC RATE · 재미용 수치", font(MONO, 22), PURPLE_DIM, 1)
    tracked(d, (800, ry + 20), "기분 좋음 · 터치 4회", font(MONO, 22), PURPLE_DIM, 1)
    d.text((64, ry + 66), "44.1%", font=font(MONO_LATIN, 62), fill=GREEN)
    block_bar(d, 330, ry + 78, 24, 11, 22, 34, 6)

    # ---- tabs ----
    ty = ry + 216
    labels = ["대사", "기분", "응원", "날씨", "일정"]
    icons = [icon_speech, icon_heart, icon_star, icon_weather, icon_calendar]
    tw = 190
    for i, (lab, ic) in enumerate(zip(labels, icons)):
        tx = 40 + i * (tw + 8)
        d.rounded_rectangle([tx, ty, tx + tw, ty + 168], radius=4, fill=PANEL, outline=BORDER, width=2)
        ic(d, tx + 62, ty + 22, GREEN if i == 0 else PURPLE_DIM)
        d.text((tx + tw // 2, ty + 110), lab, font=font(SANS, 30), fill=TEXT, anchor="ma")

    # footer
    tracked(d, (40, ty + 196), "NERV GENTAI TERMINAL 02  /  PLEASE WAIT....", font(MONO, 22), PURPLE_DIM, 2)
    # home gesture bar
    d.rounded_rectangle([420, ty + 290, 660, ty + 302], radius=6, fill=(180, 170, 210))

    img.save(ROOT / "terminal-layout-mockup.png")
    return img


def build_home():
    W, H = 1080, 1500
    img = grid_bg(W, H, 60, 9)
    d = ImageDraw.Draw(img, "RGBA")

    # status bar
    d.text((44, 20), "8:41", font=font(MONO_LATIN, 30), fill=TEXT)
    d.rounded_rectangle([960, 26, 1010, 46], radius=4, outline=TEXT, width=2)
    d.rectangle([962, 28, 1000, 44], fill=GREEN)

    # calendar widget (like benchmark home layout)
    d.rounded_rectangle([60, 90, 1020, 520], radius=34, fill=(20, 17, 26), outline=(52, 48, 66), width=2)
    d.text((64 + 36, 90 + 30), "12월", font=font(SANS, 40), fill=TEXT)
    tracked(d, (1020 - 230, 90 + 44), "SUN 21", font(MONO, 22), PURPLE_DIM, 2)
    cols = ["S", "M", "T", "W", "T", "F", "S"]
    for i, c in enumerate(cols):
        d.text((110 + i * 62, 90 + 110), c, font=font(MONO, 22), fill=PURPLE_DIM)
    day = 1
    for r in range(5):
        for c in range(7):
            if day > 31:
                break
            cx = 118 + c * 62
            cy = 90 + 160 + r * 50
            filled = day <= 21
            if filled:
                d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(70, 62, 160) if day not in (6, 13, 20) else GREEN_DARK)
                d.text((cx, cy), str(day), font=font(MONO_LATIN, 18), fill=TEXT, anchor="mm")
            else:
                d.text((cx, cy), str(day), font=font(MONO_LATIN, 18), fill=PURPLE_DIM, anchor="mm")
            day += 1
    d.text((600, 90 + 120), "오늘", font=font(SANS, 26), fill=PURPLE_DIM)
    d.text((600, 90 + 162), "12월 21일 · 월요일", font=font(SANS, 34), fill=TEXT)
    d.text((600, 90 + 250), "21 / 31", font=font(MONO_LATIN, 44), fill=GREEN)
    d.text((600, 90 + 316), "SYNC RATE 44.1%", font=font(MONO, 24), fill=PURPLE)

    # ---- small widget: idle ----
    def small_widget(y, mode):
        x, w, h = 60, 960, 360
        border = BORDER if mode == "idle" else (170, 60, 60)
        d.rounded_rectangle([x, y, x + w, y + h], radius=36, fill=(16, 13, 26), outline=border, width=3)
        # artwork on the right (square, rounded)
        src = "mini-idle.png" if mode == "idle" else "mini-alert.png"
        art = Image.open(MINI / src).convert("RGB").resize((340, 340), Image.Resampling.LANCZOS)
        mask = rounded_mask(340, 340, 28)
        img.paste(art, (x + w - 350, y + 10), mask)
        # text left
        lx = x + 40
        d.ellipse([lx, y + 34, lx + 16, y + 50], fill=GREEN if mode == "idle" else RED)
        tracked(d, (lx + 24, y + 26), "EVA-02 LINK ONLINE" if mode == "idle" else "SIGNAL UNSTABLE", font(MONO, 22), GREEN if mode == "idle" else RED, 1)
        d.text((lx, y + 64), "12.21", font=font(MONO_LATIN, 58), fill=TEXT)
        d.text((lx + 180, y + 64), "MON", font=font(MONO_LATIN, 44), fill=PURPLE_DIM)
        d.text((lx + 300, y + 64), "-2°C", font=font(MONO_LATIN, 54), fill=GREEN)
        tracked(d, (lx, y + 150), "SYNC RATE", font(MONO, 22), PURPLE_DIM, 1)
        d.text((lx + 156, y + 138), "44.1%", font=font(MONO_LATIN, 36), fill=GREEN)
        block_bar(d, lx + 292, y + 150, 10, 5 if mode == "idle" else 2, 12, 22, 4)
        d.text((lx, y + 196), "맑음 · 서울", font=font(SANS, 28), fill=TEXT)
        d.text((lx, y + 238), "최고 — 최저 -7° · 강수 1%", font=font(SANS, 20), fill=PURPLE_DIM)
        d.text((lx, y + 290), "일정 없음" if mode == "idle" else "⚠ 경고 : 재진입 확인", font=font(SANS, 26), fill=GREEN if mode == "idle" else RED)
        # caption
        cap = "mini-idle.gif  ·  mini-idle.png  (480×480 / 1024×1024)" if mode == "idle" else "mini-alert.gif  ·  mini-alert.png  (480×480 / 1024×1024)"
        tracked(d, (x + 10, y + h + 16), cap, font(MONO, 22), PURPLE_DIM, 1)

    small_widget(590, "idle")
    small_widget(1040, "alert")

    # bottom dock dots
    d.ellipse([500, 1460, 520, 1480], fill=TEXT)
    d.ellipse([550, 1460, 570, 1480], fill=PURPLE_DIM)

    img.save(ROOT / "home-widget-mockup.png")
    return img


if __name__ == "__main__":
    build_terminal()
    build_home()
    print("done")
