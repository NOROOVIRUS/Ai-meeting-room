#!/usr/bin/env python3
"""Build the Asuka widget v2 loop GIFs.

Large AVATAR WINDOW set (5 GIFs, 800x640, from frames/01..05)
Small home-screen widget set (2 GIFs, 480x480, from mini/*.png)
"""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageDraw

ROOT = Path(__file__).resolve().parent
FRAMES = ROOT / "frames"
MINI = ROOT / "mini"
OUT = ROOT

LARGE_W, LARGE_H = 800, 640  # 5:4 — benchmark AVATAR WINDOW ~1.22:1
MINI_W = 480                 # square home-screen widget thumbnail

LOOKUP = {
    "01": "01-base-idle.png",
    "02": "02-blink.png",
    "03": "03-point.png",
    "04": "04-stretch.png",
    "05": "05-talk.png",
}

MINI_LOOKUP = {
    "mi": "mini-idle.png",
    "mb": "mini-blink.png",
    "ma": "mini-alert.png",
}


def load_large(name: str) -> Image.Image:
    im = Image.open(FRAMES / LOOKUP[name]).convert("RGB")
    return im.resize((LARGE_W, LARGE_H), Image.Resampling.LANCZOS)


def load_mini(name: str) -> Image.Image:
    im = Image.open(MINI / MINI_LOOKUP[name]).convert("RGB")
    return im.resize((MINI_W, MINI_W), Image.Resampling.LANCZOS)


def build_palette(frames: list[Image.Image], cols: int, thumb: tuple[int, int]) -> Image.Image:
    """One shared 256-colour palette for every frame of a set, so nothing flickers."""
    sheet = Image.new("RGB", (thumb[0] * cols, thumb[1]), (0, 0, 0))
    for i, f in enumerate(frames):
        sheet.paste(f.resize(thumb, Image.Resampling.LANCZOS), (i * thumb[0], 0))
    # MAXCOVERAGE keeps saturated eye blues that MEDIANCUT turns teal
    return sheet.quantize(colors=256, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE)


def blend(a: Image.Image, b: Image.Image, alpha: float) -> Image.Image:
    return Image.blend(a, b, alpha)


def save_gif(path: Path, frames: list[Image.Image], durations: list[int], palette: Image.Image):
    qs = [f.quantize(palette=palette, dither=Image.Dither.FLOYDSTEINBERG) for f in frames]
    qs[0].save(
        path,
        save_all=True,
        append_images=qs[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=1,
    )


def glitch_frame(im: Image.Image, seed: int = 7) -> Image.Image:
    """CRT glitch: shift a few horizontal bands + red scanlines."""
    w, h = im.size
    out = im.copy()
    bands = [(0.12, 0.20, 14), (0.38, 0.45, -18), (0.55, 0.62, 10), (0.72, 0.80, -12)]
    for i, (y0, y1, dx) in enumerate(bands):
        top, bottom = int(h * y0), int(h * y1)
        band = im.crop((0, top, w, bottom))
        out.paste(band, (dx, top))
    # red scanline tint on every 4th line
    draw = ImageDraw.Draw(out, "RGBA")
    for y in range(0, h, 4):
        draw.line([(0, y), (w, y)], fill=(255, 40, 30, 46), width=1)
    # one bright red horizontal tear
    tear_y = int(h * 0.47)
    draw.line([(0, tear_y), (w, tear_y)], fill=(255, 60, 40, 200), width=2)
    return out


def red_boost(im: Image.Image, f: float = 1.22) -> Image.Image:
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * f)))
    out = Image.merge("RGB", (r, g, b))
    return ImageEnhance.Brightness(out).enhance(1.06)


def main():
    large = {k: load_large(k) for k in LOOKUP}
    pal_large = build_palette([large[k] for k in LOOKUP], 5, (400, 320))

    # 1) idle: long base → natural double blink (3.6 s loop)
    save_gif(
        OUT / "asuka-idle.gif",
        [
            large["01"],
            blend(large["01"], large["02"], 0.5),
            large["02"],
            blend(large["01"], large["02"], 0.5),
            large["01"],
            blend(large["01"], large["02"], 0.5),
            large["02"],
            blend(large["01"], large["02"], 0.5),
        ],
        [2300, 60, 110, 60, 760, 60, 110, 60],
        pal_large,
    )

    # 2) blink: sleepy slow blink (1.96 s loop)
    save_gif(
        OUT / "asuka-blink.gif",
        [
            large["01"],
            blend(large["01"], large["02"], 0.5),
            large["02"],
            blend(large["01"], large["02"], 0.5),
        ],
        [700, 80, 1080, 80],
        pal_large,
    )

    # 3) point: confident finger-point swap (2.0 s loop)
    save_gif(
        OUT / "asuka-point.gif",
        [
            large["01"],
            blend(large["01"], large["03"], 0.5),
            large["03"],
            blend(large["01"], large["03"], 0.5),
        ],
        [760, 70, 1100, 70],
        pal_large,
    )

    # 4) stretch: stretch swap (2.34 s loop)
    save_gif(
        OUT / "asuka-stretch.gif",
        [
            large["01"],
            blend(large["01"], large["04"], 0.5),
            large["04"],
            blend(large["01"], large["04"], 0.5),
        ],
        [800, 70, 1400, 70],
        pal_large,
    )

    # 5) talk: fast mouth flap loop (1.12 s loop)
    save_gif(
        OUT / "asuka-talk.gif",
        [large["05"], large["01"], large["05"], large["01"], large["05"], large["01"]],
        [130, 110, 100, 120, 170, 490],
        pal_large,
    )

    # ---- mini home-screen widget set ----
    mini = {k: load_mini(k) for k in MINI_LOOKUP}
    pal_mini = build_palette([mini[k] for k in MINI_LOOKUP], 3, (240, 240))

    # mini-idle: gentle blink loop (3.44 s)
    save_gif(
        OUT / "mini-idle.gif",
        [
            mini["mi"],
            blend(mini["mi"], mini["mb"], 0.5),
            mini["mb"],
            blend(mini["mi"], mini["mb"], 0.5),
            mini["mi"],
            blend(mini["mi"], mini["mb"], 0.5),
            mini["mb"],
            blend(mini["mi"], mini["mb"], 0.5),
        ],
        [2100, 60, 110, 60, 860, 60, 110, 60],
        pal_mini,
    )

    # mini-alert: red warning pulse + glitch flicker (1.8 s)
    a = mini["ma"]
    ab = red_boost(a)
    ag = glitch_frame(a)
    save_gif(
        OUT / "mini-alert.gif",
        [a, ab, a, ab, ag, a, ab, a],
        [520, 90, 150, 90, 80, 520, 90, 260],
        pal_mini,
    )


if __name__ == "__main__":
    main()
