#!/usr/bin/env python3
"""Render Xiaohongshu 3:4 experience-note pages from a JSON spec."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageDraw, ImageFilter, ImageFont


DEFAULT_W = 1242
DEFAULT_H = 1660
MARGIN_X = 86
BG_TOP = "#F7F3EA"
BG_BOTTOM = "#ECF5F3"
TEXT = "#121A2C"
MUTED = "#5F6B7E"
BLUE = "#1D6BFF"
GREEN = "#18B966"
CARD = "#FFFFFF"
STROKE = "#DFE3EA"


def hex_rgb(value: str) -> tuple[int, int, int]:
    value = value.strip().lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def lerp(a: int, b: int, t: float) -> int:
    return round(a + (b - a) * t)


def gradient(size: tuple[int, int], top: str, bottom: str) -> Image.Image:
    w, h = size
    a = hex_rgb(top)
    b = hex_rgb(bottom)
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        color = tuple(lerp(a[i], b[i], t) for i in range(3))
        for x in range(w):
            px[x, y] = color
    return img.convert("RGBA")


def font_path() -> str | None:
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    return None


FONT_PATH = font_path()


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if FONT_PATH:
        return ImageFont.truetype(FONT_PATH, size=size)
    return ImageFont.load_default()


def text_len(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont) -> float:
    return draw.textlength(text, font=font)


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.ImageFont,
    max_width: int,
) -> list[str]:
    lines: list[str] = []
    for raw in str(text).splitlines() or [""]:
        current = ""
        for ch in raw:
            candidate = current + ch
            if current and text_len(draw, candidate, font) > max_width:
                lines.append(current)
                current = ch
            else:
                current = candidate
        if current:
            lines.append(current)
    return lines


def draw_wrapped(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    font: ImageFont.ImageFont,
    fill: str,
    max_width: int,
    line_gap: int = 10,
    max_lines: int | None = None,
) -> int:
    x, y = xy
    lines = wrap_text(draw, text, font, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    line_h = math.ceil(font.size * 1.22) if hasattr(font, "size") else 24
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += line_h + line_gap
    return y


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius=radius, fill=255)
    return mask


def crop_source(img: Image.Image, crop: Iterable[float] | None) -> Image.Image:
    if not crop:
        return img
    left, top, width, height = list(crop)
    w, h = img.size
    box = (
        round(left * w),
        round(top * h),
        round((left + width) * w),
        round((top + height) * h),
    )
    return img.crop(box)


def fit_image(img: Image.Image, size: tuple[int, int], mode: str = "cover") -> Image.Image:
    iw, ih = img.size
    tw, th = size
    scale = max(tw / iw, th / ih) if mode == "cover" else min(tw / iw, th / ih)
    nw, nh = round(iw * scale), round(ih * scale)
    resized = img.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", size, (255, 255, 255, 0))
    canvas.alpha_composite(resized, ((tw - nw) // 2, (th - nh) // 2))
    return canvas


def paste_image(
    canvas: Image.Image,
    draw: ImageDraw.ImageDraw,
    item: dict,
    base_dir: Path,
) -> None:
    x, y, w, h = [int(v) for v in item["box"]]
    radius = int(item.get("radius", 34))
    path = (base_dir / item["path"]).resolve()
    img = Image.open(path).convert("RGBA")
    img = crop_source(img, item.get("crop"))
    img = fit_image(img, (w, h), item.get("fit", "cover"))

    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=(20, 30, 45, 38))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    canvas.alpha_composite(shadow, (0, 10))

    mask = rounded_mask((w, h), radius)
    canvas.paste(img, (x, y), mask)
    draw.rounded_rectangle((x, y, x + w, y + h), radius=radius, outline="#FFFFFF", width=5)


def draw_badge(draw: ImageDraw.ImageDraw, text: str, x: int, y: int) -> None:
    f = load_font(34)
    pad_x, pad_y = 28, 12
    w = math.ceil(text_len(draw, text, f) + pad_x * 2)
    h = 64
    draw.rounded_rectangle((x, y, x + w, y + h), radius=32, fill="#FFFFFFEE", outline=STROKE, width=2)
    draw.text((x + pad_x, y + pad_y), text, font=f, fill="#2D374B")


def draw_headline(draw: ImageDraw.ImageDraw, headline: list[dict] | str, x: int, y: int, max_width: int) -> int:
    if isinstance(headline, str):
        headline = [{"text": headline}]
    for part in headline:
        f = load_font(int(part.get("size", 88)))
        fill = part.get("color", TEXT)
        y = draw_wrapped(draw, (x, y), part.get("text", ""), f, fill, max_width, line_gap=0)
    return y


def draw_stats(draw: ImageDraw.ImageDraw, stats: list[dict], y: int, width: int) -> int:
    if not stats:
        return y
    gap = 26
    count = len(stats)
    card_w = (width - gap * (count - 1)) // count
    card_h = 148
    for i, stat in enumerate(stats):
        x = MARGIN_X + i * (card_w + gap)
        draw.rounded_rectangle((x, y, x + card_w, y + card_h), radius=30, fill=CARD, outline=STROKE, width=2)
        draw.text((x + 28, y + 24), stat.get("title", ""), font=load_font(48), fill=TEXT)
        draw_wrapped(draw, (x + 28, y + 88), stat.get("body", ""), load_font(28), MUTED, card_w - 56, line_gap=2, max_lines=2)
    return y + card_h


def draw_cards(draw: ImageDraw.ImageDraw, cards: list[dict], y: int, width: int) -> int:
    for i, card in enumerate(cards):
        x = int(card.get("x", MARGIN_X))
        w = int(card.get("w", width))
        body = card.get("body", "")
        title = card.get("title", "")
        h = int(card.get("h", 214))
        draw.rounded_rectangle((x, y, x + w, y + h), radius=34, fill=CARD, outline=STROKE, width=2)
        if "number" in card:
            draw.rounded_rectangle((x + 34, y + 30, x + 94, y + 90), radius=18, fill=TEXT)
            draw.text((x + 54, y + 38), str(card["number"]), font=load_font(34), fill="#FFFFFF")
            text_x = x + 120
        else:
            text_x = x + 34
        draw_wrapped(draw, (text_x, y + 34), title, load_font(40), TEXT, w - (text_x - x) - 34, line_gap=2, max_lines=2)
        draw_wrapped(draw, (text_x, y + 104), body, load_font(30), MUTED, w - (text_x - x) - 34, line_gap=5, max_lines=3)
        y += h + int(card.get("gap", 24))
    return y


def draw_timeline(draw: ImageDraw.ImageDraw, items: list[dict], y: int, width: int) -> int:
    if not items:
        return y
    gap = 76
    card_w = (width - gap * (len(items) - 1)) // len(items)
    card_h = 160
    arrow_f = load_font(42)
    for i, item in enumerate(items):
        x = MARGIN_X + i * (card_w + gap)
        draw.rounded_rectangle((x, y, x + card_w, y + card_h), radius=28, fill=CARD, outline=STROKE, width=2)
        draw_wrapped(draw, (x + 26, y + 26), item.get("title", ""), load_font(36), TEXT, card_w - 52, line_gap=0, max_lines=1)
        draw_wrapped(draw, (x + 26, y + 86), item.get("body", ""), load_font(28), MUTED, card_w - 52, line_gap=0, max_lines=2)
        if i < len(items) - 1:
            ax = x + card_w + 20
            draw.text((ax, y + 56), "->", font=arrow_f, fill=BLUE)
    return y + card_h


def draw_footer(draw: ImageDraw.ImageDraw, footer: str | dict, y: int, width: int) -> None:
    if not footer:
        return
    if isinstance(footer, str):
        footer = {"text": footer}
    h = int(footer.get("h", 136))
    fill = footer.get("fill", "#132033")
    text_fill = footer.get("color", "#FFFFFF")
    draw.rounded_rectangle((MARGIN_X, y, MARGIN_X + width, y + h), radius=30, fill=fill)
    draw_wrapped(draw, (MARGIN_X + 34, y + 28), footer.get("text", ""), load_font(int(footer.get("size", 36))), text_fill, width - 68, line_gap=6, max_lines=2)


def render_page(page: dict, base_dir: Path, output_dir: Path, canvas_size: tuple[int, int]) -> Path:
    w, h = canvas_size
    img = gradient(canvas_size, page.get("bg_top", BG_TOP), page.get("bg_bottom", BG_BOTTOM))
    draw = ImageDraw.Draw(img)
    content_w = w - MARGIN_X * 2

    y = int(page.get("start_y", 88))
    if page.get("badge"):
        draw_badge(draw, page["badge"], MARGIN_X, y)
    if page.get("top_right"):
        f = load_font(34)
        tr = page["top_right"]
        draw.text((w - MARGIN_X - text_len(draw, tr, f), y + 14), tr, font=f, fill="#344258")
    y = int(page.get("headline_y", y + 128))

    if page.get("headline"):
        y = draw_headline(draw, page["headline"], MARGIN_X, y, content_w)
    if page.get("subtitle"):
        y = draw_wrapped(draw, (MARGIN_X, y + 22), page["subtitle"], load_font(34), MUTED, content_w, line_gap=8, max_lines=3)

    if page.get("stats"):
        y = max(int(page.get("stats_y", y + 42)), y + 42)
        y = draw_stats(draw, page["stats"], y, content_w) + 42

    for item in page.get("images", []):
        paste_image(img, draw, item, base_dir)

    y = max(int(page.get("cards_y", y)), y)
    if page.get("cards"):
        y = draw_cards(draw, page["cards"], y, content_w)

    if page.get("timeline"):
        y = max(int(page.get("timeline_y", y + 20)), y + 20)
        y = draw_timeline(draw, page["timeline"], y, content_w)

    footer_y = int(page.get("footer_y", h - 222))
    draw_footer(draw, page.get("footer", ""), footer_y, content_w)

    filename = page.get("filename", "page.png")
    out = output_dir / filename
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, quality=95)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("spec", type=Path, help="JSON render spec")
    parser.add_argument("--output", type=Path, default=None, help="Output directory")
    args = parser.parse_args()

    spec_path = args.spec.resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    canvas = spec.get("canvas", {})
    canvas_size = (int(canvas.get("width", DEFAULT_W)), int(canvas.get("height", DEFAULT_H)))
    output_dir = (args.output or Path(spec.get("output_dir", "xhs-output"))).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    for idx, page in enumerate(spec.get("pages", []), start=1):
        page.setdefault("filename", f"{idx:02d}.png")
        out = render_page(page, spec_path.parent, output_dir, canvas_size)
        print(out)


if __name__ == "__main__":
    main()
