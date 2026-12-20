#!/usr/bin/env python3
"""Build gif-preview-sheet-v2.png — a one-page contact sheet for the Asuka widget v2 asset set."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
MONO = "/usr/share/fonts/pickle-hwp/NotoSansMonoCJKkr-Regular.ttf"
LATIN = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"

BG = (8, 7, 14)
PANEL = (16, 13, 27)
BORDER = (58, 44, 98)
PURPLE = (169, 123, 255)
PURPLE_DIM = (140, 122, 188)
GREEN = (88, 255, 122)
GREEN_DIM = (48, 150, 84)
TEXT = (238, 234, 255)
AMBER = (255, 179, 71)
RED = (255, 70, 70)


def f(path, size):
    return ImageFont.truetype(path, size)


def tracked(d, xy, text, fnt, fill, tracking=1):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + tracking
    return x


def gif_frame(path, idx, size):
    im = Image.open(path)
    im.seek(min(idx, im.n_frames - 1))
    return im.convert("RGB").resize(size, Image.Resampling.LANCZOS)


def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
    return m


def main():
    W, H = 1800, 2300
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    # faint grid
    for x in range(0, W, 72):
        d.line([(x, 0), (x, H)], fill=(120, 90, 220, 10))
    for y in range(0, H, 72):
        d.line([(0, y), (W, y)], fill=(120, 90, 220, 10))

    # ---- header ----
    tracked(d, (64, 40), "ASUKA WIDGET v2", f(LATIN, 84), TEXT, 2)
    tracked(d, (68, 148), "NERV ENTRY PLUG SET  ·  벤치마크 @svaha_paritta 대응  ·  2026-12-21", f(MONO, 28), PURPLE, 1)
    badges = ["KEY ART ×5 (1120×895)", "LOOP GIF ×5 (800×640)", "MINI PNG ×3 / GIF ×2 (480×480)", "MOCKUP ×2"]
    bx = W - 64
    for b in reversed(badges):
        tw = d.textlength(b, font=f(MONO, 20)) + 32
        bx -= tw + 10
        d.rounded_rectangle([bx, 192, bx + tw, 234], radius=4, fill=(18, 14, 32), outline=GREEN_DIM, width=2)
        d.text((bx + 16, 201), b, font=f(MONO, 20), fill=GREEN)
    d.rounded_rectangle([64, 252, W - 64, 254], radius=1, fill=BORDER)

    # ---- section 1: large set ----
    y = 288
    tracked(d, (64, y), "01 / LARGE AVATAR WINDOW — 원화 5종 (1120×895) · 루프 GIF 5종 (800×640, 5:4)", f(MONO, 32), GREEN, 1)
    tiles = [
        ("01", "asuka-idle.gif", "IDLE", "3.52s · 8f", "01-base-idle.png", 0),
        ("02", "asuka-blink.gif", "BLINK", "1.94s · 4f", "02-blink.png", 2),
        ("03", "asuka-point.gif", "POINT", "2.00s · 4f", "03-point.png", 2),
        ("04", "asuka-stretch.gif", "STRETCH", "2.34s · 4f", "04-stretch.png", 2),
        ("05", "asuka-talk.gif", "TALK", "1.12s · 6f", "05-talk.png", 0),
    ]
    tw, th = 326, 261
    gap = 19
    y_img = y + 58
    for i, (num, gif, label, timing, png, idx) in enumerate(tiles):
        x = 64 + i * (tw + gap)
        d.rounded_rectangle([x - 1, y_img - 1, x + tw + 1, y_img + th + 1], radius=2, outline=BORDER, width=2)
        img.paste(gif_frame(ROOT / gif, idx, (tw, th)), (x, y_img))
        d.text((x, y_img + th + 14), f"{num} · {label}", font=f(MONO, 26), fill=TEXT)
        d.text((x, y_img + th + 50), gif, font=f(MONO, 20), fill=GREEN)
        d.text((x, y_img + th + 78), f"{timing} · {png}", font=f(MONO, 18), fill=PURPLE_DIM)

    # ---- section 2: mini set ----
    y = y_img + th + 132
    tracked(d, (64, y), "02 / MINI HOME WIDGET — 미니 원화 3종 (1024×1024) · 루프 GIF 2종 (480×480)", f(MONO, 32), GREEN, 1)
    mini_tiles = [
        ("mini/mini-idle.png", None, "MINI-IDLE · PNG", "미니 원화 1024²"),
        ("mini/mini-blink.png", None, "MINI-BLINK · PNG", "미니 원화 1024²"),
        ("mini/mini-alert.png", None, "MINI-ALERT · PNG", "미니 원화 1024²"),
        ("mini-idle.gif", 0, "mini-idle.gif", "3.42s · 8f · 480²"),
        ("mini-alert.gif", 4, "mini-alert.gif", "1.80s · 8f · 480²"),
    ]
    sw = 286
    sg = 32
    y_img2 = y + 58
    for i, (path, idx, label, sub) in enumerate(mini_tiles):
        x = 64 + i * (sw + sg)
        if idx is None:
            im = Image.open(ROOT / path).convert("RGB").resize((sw, sw), Image.Resampling.LANCZOS)
        else:
            im = gif_frame(ROOT / path, idx, (sw, sw))
        mask = rounded_mask(sw, sw, 22)
        img.paste(im, (x, y_img2), mask)
        d.rounded_rectangle([x - 1, y_img2 - 1, x + sw + 1, y_img2 + sw + 1], radius=23, outline=BORDER, width=2)
        d.text((x, y_img2 + sw + 12), label, font=f(MONO, 24), fill=TEXT)
        d.text((x, y_img2 + sw + 46), sub, font=f(MONO, 19), fill=GREEN if idx is not None else PURPLE_DIM)

    # ---- section 3: mockups ----
    y = y_img2 + sw + 120
    tracked(d, (64, y), "03 / NERV TERMINAL LAYOUT MOCKUP — 풀스크린 터미널 (1080×2400) · 홈화면 작은 위젯 (1080×1500)", f(MONO, 32), GREEN, 1)
    y_m = y + 58
    term = Image.open(ROOT / "terminal-layout-mockup.png").convert("RGB")
    home = Image.open(ROOT / "home-widget-mockup.png").convert("RGB")
    h_box = 900
    tw_m = round(term.width * h_box / term.height)
    hw_m = round(home.width * h_box / home.height)
    term_s = term.resize((tw_m, h_box), Image.Resampling.LANCZOS)
    home_s = home.resize((hw_m, h_box), Image.Resampling.LANCZOS)
    img.paste(term_s, (64, y_m))
    d.rounded_rectangle([63, y_m - 1, 64 + tw_m + 1, y_m + h_box + 1], radius=2, outline=BORDER, width=2)
    hx = 64 + tw_m + 34
    img.paste(home_s, (hx, y_m))
    d.rounded_rectangle([hx - 1, y_m - 1, hx + hw_m + 1, y_m + h_box + 1], radius=2, outline=BORDER, width=2)
    # side caption
    cx = hx + hw_m + 30
    lines = [
        ("terminal-layout-mockup.png", TEXT),
        ("1080×2400 · 풀스크린", PURPLE_DIM),
        ("AVATAR WINDOW 5:4", GREEN),
        ("오버레이: CAM_02 · SIGNAL STABLE", PURPLE_DIM),
        ("대사 타이핑 · SYNC RATE 바", PURPLE_DIM),
        ("", TEXT),
        ("home-widget-mockup.png", TEXT),
        ("1080×1500 · 홈화면", PURPLE_DIM),
        ("미니 위젯 2×1 (960×360)", GREEN),
        ("idle / alert 두 상태", PURPLE_DIM),
        ("", TEXT),
        ("raw base", PURPLE_DIM),
        ("github.com/NOROOVIRUS/", GREEN),
        ("Ai-meeting-room/tree/main/", GREEN),
        ("asuka-widget-v2/", GREEN),
    ]
    for i, (ln, col) in enumerate(lines):
        d.text((cx, y_m + 6 + i * 40), ln, font=f(MONO, 22), fill=col)

    # footer
    fy = y_m + h_box + 34
    d.rounded_rectangle([64, fy, W - 64, fy + 2], radius=1, fill=BORDER)
    tracked(d, (64, fy + 18), "Asuka NERV widget v2  ·  팬아트 개인 위젯용 (공식 라이선스 아님)  ·  민감정보 없음", f(MONO, 22), PURPLE_DIM, 1)
    tracked(d, (W - 64 - 660, fy + 18), "gif-preview-sheet-v2.png", f(MONO, 22), GREEN_DIM, 1)

    img.save(ROOT / "gif-preview-sheet-v2.png")
    print("saved", img.size)


if __name__ == "__main__":
    main()
