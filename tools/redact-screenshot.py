#!/usr/bin/env python3
"""Redact personal or tenant data in a screenshot before it is published (#530).

Covers regions with a flat box (or a box with replacement text), optionally
crops, removes metadata, and then checks that no original pixel is left inside
any redacted region. Needs only Pillow (`python3 -m pip install Pillow`).

Typical use:

    # 1. Find coordinates: writes a copy with a pixel grid to the temp folder
    python tools/redact-screenshot.py media/loc/en/x/shot.png --grid

    # 2. Check the boxes: writes a copy with red outlines, the file is unchanged
    python tools/redact-screenshot.py media/loc/en/x/shot.png \
        --box 120,40,380,62 --box 120,70,300,92 --preview

    # 3. Redact in place (a backup of the original goes to the temp folder)
    python tools/redact-screenshot.py media/loc/en/x/shot.png \
        --box 120,40,380,62 --replace 120,70,300,92 "user@example.com"

    # 4. Check a file later (metadata, and that the boxes are flat)
    python tools/redact-screenshot.py media/loc/en/x/shot.png --check --box 120,40,380,62

Coordinates are pixels in the image file as x1,y1,x2,y2 (top-left and
bottom-right corner, x2 and y2 exclusive). Retina screenshots are twice the
size of what you see on screen, so always take coordinates from --grid.

Boxes can also come from a JSON file (--boxes), which is handy when the same
screen is redacted again later:

    {"fill": "#DCDCDC",
     "crop": [0, 0, 900, 500],
     "boxes": [{"box": [120, 40, 380, 62]},
               {"box": [120, 70, 300, 92], "replace": "user@example.com"}]}

Retake screenshots on a tenant with GDPR-safe data first. Use this tool only
when a retake isn't possible.

Exit codes: 0 done, 1 verification failed, 2 usage error.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    sys.exit("Pillow is missing. Install it with: python3 -m pip install Pillow")

HOUSE_GRAY = (220, 220, 220)  # the flat light gray used in published screenshots
TEMP_DIR = Path(tempfile.gettempdir()) / "redact-screenshot"
# Metadata kept on save. Everything else (text chunks, EXIF, XMP) is dropped.
KEEP_INFO = ("icc_profile", "dpi")


class UsageError(Exception):
    pass


@dataclass
class Region:
    box: tuple[int, int, int, int]
    replace: str | None = None


# ---------------------------------------------------------------- parsing


def parse_box(text: str) -> tuple[int, int, int, int]:
    try:
        parts = [int(round(float(p))) for p in text.replace(" ", "").split(",")]
    except ValueError:
        raise UsageError(f"not a box: {text!r} (expected x1,y1,x2,y2)")
    if len(parts) != 4:
        raise UsageError(f"not a box: {text!r} (expected x1,y1,x2,y2)")
    x1, y1, x2, y2 = parts
    if x2 <= x1 or y2 <= y1:
        raise UsageError(f"empty box: {text!r} (x2 must be > x1 and y2 > y1)")
    return x1, y1, x2, y2


def parse_color(text: str | None, image: Image.Image | None = None,
                box: tuple[int, int, int, int] | None = None) -> tuple[int, int, int]:
    if text is None or text in ("gray", "grey"):
        return HOUSE_GRAY
    if text == "auto":
        if image is None or box is None:
            return HOUSE_GRAY
        return border_color(image, box)
    value = text.lstrip("#")
    if len(value) != 6:
        raise UsageError(f"not a color: {text!r} (use gray, auto, or #RRGGBB)")
    try:
        return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]
    except ValueError:
        raise UsageError(f"not a color: {text!r} (use gray, auto, or #RRGGBB)")


def border_color(image: Image.Image, box: tuple[int, int, int, int]) -> tuple[int, int, int]:
    """Most common color in a 2 px ring just outside the box (the background)."""
    x1, y1, x2, y2 = box
    w, h = image.size
    rgb = image.convert("RGB")
    counts: dict[tuple[int, int, int], int] = {}
    for x in range(max(x1 - 2, 0), min(x2 + 2, w)):
        for y in (*range(max(y1 - 2, 0), max(y1, 0)), *range(min(y2, h), min(y2 + 2, h))):
            c = rgb.getpixel((x, y))
            counts[c] = counts.get(c, 0) + 1
    for y in range(max(y1, 0), min(y2, h)):
        for x in (*range(max(x1 - 2, 0), max(x1, 0)), *range(min(x2, w), min(x2 + 2, w))):
            c = rgb.getpixel((x, y))
            counts[c] = counts.get(c, 0) + 1
    if not counts:
        return HOUSE_GRAY
    return max(counts, key=counts.get)


def load_spec(args: argparse.Namespace) -> tuple[list[Region], tuple | None, str | None]:
    regions: list[Region] = []
    crop = parse_box(args.crop) if args.crop else None
    fill = args.fill
    if args.boxes:
        try:
            data = json.loads(Path(args.boxes).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise UsageError(f"cannot read {args.boxes}: {exc}")
        for item in data.get("boxes", []):
            box = parse_box(",".join(str(v) for v in item["box"]))
            regions.append(Region(box, item.get("replace")))
        if crop is None and data.get("crop"):
            crop = parse_box(",".join(str(v) for v in data["crop"]))
        if fill is None:
            fill = data.get("fill")
    for text in args.box or []:
        regions.append(Region(parse_box(text)))
    for box_text, replacement in args.replace or []:
        regions.append(Region(parse_box(box_text), replacement))
    return regions, crop, fill


# ---------------------------------------------------------------- core


def clip(box, size):
    x1, y1, x2, y2 = box
    w, h = size
    return max(x1, 0), max(y1, 0), min(x2, w), min(y2, h)


SYSTEM_FONTS = (
    "C:/Windows/Fonts/segoeui.ttf",            # Windows
    "/System/Library/Fonts/Helvetica.ttc",      # macOS
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",  # Linux
)


def load_font(path: str | None, size: int):
    if path:
        return ImageFont.truetype(path, size)
    for candidate in SYSTEM_FONTS:
        if Path(candidate).is_file():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow < 10.1
        return ImageFont.load_default()


def render_region(size: tuple[int, int], fill, text: str | None, font, text_color):
    """The exact pixels a redacted region gets. Also used to verify it."""
    tile = Image.new("RGB", size, fill)
    if text:
        draw = ImageDraw.Draw(tile)
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        pad = 1  # start the box where the original text starts
        y = (size[1] - (bottom - top)) // 2 - top
        draw.text((pad - left, y), text, font=font, fill=text_color)
    return tile


def redact(image: Image.Image, regions: list[Region], fill_spec: str | None, font_path: str | None,
           font_size: int | None, text_color) -> tuple[Image.Image, list[tuple[tuple, Image.Image]]]:
    """Return the redacted image and, per region, the clipped box and expected tile."""
    original = image
    has_alpha = image.mode in ("RGBA", "LA") or "transparency" in image.info
    mode = "RGBA" if has_alpha else "RGB"
    out = image.convert(mode)
    expected = []
    for region in regions:
        box = clip(region.box, out.size)
        if box[2] <= box[0] or box[3] <= box[1]:
            raise UsageError(f"box {region.box} is outside the image {out.size}")
        fill = parse_color(fill_spec, original, box)
        size = (box[2] - box[0], box[3] - box[1])
        font = load_font(font_path, font_size or max(10, int(size[1] * 0.78)))
        tile = render_region(size, fill, region.replace, font, text_color)
        out.paste(tile.convert(mode), box[:2])
        expected.append((box, tile))
    return out, expected


def verify_regions(image: Image.Image, expected: list[tuple[tuple, Image.Image]],
                   offset: tuple[int, int] = (0, 0)) -> list[str]:
    """Every redacted region must match its rendered tile pixel for pixel."""
    problems = []
    rgb = image.convert("RGB")
    ox, oy = offset
    for box, tile in expected:
        x1, y1, x2, y2 = box[0] - ox, box[1] - oy, box[2] - ox, box[3] - oy
        vis = clip((x1, y1, x2, y2), rgb.size)
        if vis[2] <= vis[0] or vis[3] <= vis[1]:
            continue  # cropped away entirely
        got = rgb.crop(vis)
        want = tile.crop((vis[0] - x1, vis[1] - y1, vis[2] - x1, vis[3] - y1))
        if got.tobytes() != want.tobytes():
            problems.append(f"region {box}: pixels differ from the redaction, original content may remain")
    return problems


def is_flat(image: Image.Image, box) -> bool:
    region = image.convert("RGB").crop(clip(box, image.size))
    extrema = region.getextrema()
    return all(lo == hi for lo, hi in extrema)


def metadata_report(path: Path) -> list[str]:
    """Metadata keys in the saved file, other than the ones we keep on purpose."""
    with Image.open(path) as im:
        keys = [k for k in im.info if k not in KEEP_INFO and k not in ("transparency", "gamma")]
        text = getattr(im, "text", {}) or {}
        keys += [f"text:{k}" for k in text if f"text:{k}" not in keys and k not in im.info]
    return keys


def save_clean(image: Image.Image, source_info: dict, path: Path, fmt: str, quantize: bool):
    clean = Image.frombytes(image.mode, image.size, image.tobytes())
    kwargs = {k: source_info[k] for k in KEEP_INFO if k in source_info}
    if fmt == "PNG":
        kwargs["optimize"] = True
        if quantize:
            clean = clean.quantize(colors=256, method=Image.Quantize.FASTOCTREE
                                   if clean.mode == "RGBA" else Image.Quantize.MEDIANCUT,
                                   dither=Image.Dither.NONE)
    elif fmt == "JPEG":
        clean = clean.convert("RGB")
        kwargs["quality"] = 92
    clean.save(path, format=fmt, **kwargs)


# ---------------------------------------------------------------- helpers for review


def write_temp_copy(image: Image.Image, src: Path, suffix: str) -> Path:
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = TEMP_DIR / f"{src.stem}-{suffix}-{stamp}.png"
    image.save(path)
    return path


def grid_image(image: Image.Image, step: int = 50) -> Image.Image:
    out = image.convert("RGB")
    overlay = Image.new("RGBA", out.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font = load_font(None, 11)
    w, h = out.size
    for x in range(0, w, step):
        draw.line([(x, 0), (x, h)], fill=(255, 0, 160, 150 if x % (step * 2) == 0 else 70), width=1)
        if x % (step * 2) == 0:
            draw.text((x + 2, 2), str(x), fill=(200, 0, 120, 255), font=font)
    for y in range(0, h, step):
        draw.line([(0, y), (w, y)], fill=(255, 0, 160, 150 if y % (step * 2) == 0 else 70), width=1)
        if y % (step * 2) == 0 and y:
            draw.text((2, y + 2), str(y), fill=(200, 0, 120, 255), font=font)
    return Image.alpha_composite(out.convert("RGBA"), overlay).convert("RGB")


def preview_image(image: Image.Image, regions: list[Region], crop) -> Image.Image:
    out = image.convert("RGB")
    draw = ImageDraw.Draw(out)
    font = load_font(None, 12)
    for i, region in enumerate(regions, 1):
        draw.rectangle([region.box[0], region.box[1], region.box[2] - 1, region.box[3] - 1],
                       outline=(230, 0, 0), width=2)
        label = f"{i}" + (f": {region.replace}" if region.replace else "")
        draw.text((region.box[0] + 2, max(region.box[1] - 14, 0)), label, fill=(230, 0, 0), font=font)
    if crop:
        draw.rectangle([crop[0], crop[1], crop[2] - 1, crop[3] - 1], outline=(0, 90, 230), width=2)
    return out


# ---------------------------------------------------------------- main


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Redact regions of a screenshot with a flat box or replacement text, then verify.",
        epilog="Retake on a tenant with GDPR-safe data first. Redact only when a retake isn't possible.")
    p.add_argument("image", help="screenshot to redact (PNG or JPEG)")
    p.add_argument("--box", action="append", metavar="X1,Y1,X2,Y2", help="region to cover with a flat box (repeatable)")
    p.add_argument("--replace", nargs=2, action="append", metavar=("X1,Y1,X2,Y2", "TEXT"),
                   help="region to cover and write fictional TEXT on, for example user@example.com (repeatable)")
    p.add_argument("--boxes", metavar="JSON", help="read boxes, crop and fill from a JSON file")
    p.add_argument("--crop", metavar="X1,Y1,X2,Y2", help="crop to this region after redacting")
    p.add_argument("--fill", metavar="COLOR",
                   help="gray (default, the house light gray), auto (the color around each box), or #RRGGBB")
    p.add_argument("--text-color", metavar="#RRGGBB", default="#222222", help="color of replacement text")
    p.add_argument("--font", metavar="TTF", help="font file for replacement text (default: Segoe UI, Helvetica or Arial if found)")
    p.add_argument("--font-size", type=int, help="font size in pixels (default: about 80%% of the box height)")
    p.add_argument("--out", metavar="PATH", help="write here instead of overwriting the image")
    p.add_argument("--quantize", action="store_true", help="reduce a PNG to 256 colors to make it smaller")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--grid", action="store_true", help="write a copy with a pixel grid to the temp folder and stop")
    mode.add_argument("--preview", action="store_true", help="write a copy with the boxes outlined to the temp folder and stop")
    mode.add_argument("--check", action="store_true", help="report metadata and whether the given boxes are flat; change nothing")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    src = Path(args.image)
    if not src.is_file():
        print(f"error: {src} not found", file=sys.stderr)
        return 2
    try:
        regions, crop, fill = load_spec(args)
        with Image.open(src) as opened:
            opened.load()
            image = opened.copy()
            fmt = opened.format or "PNG"
            info = dict(opened.info)
        print(f"{src}: {image.size[0]} x {image.size[1]} px, {fmt}")

        if args.grid:
            print(f"grid copy: {write_temp_copy(grid_image(image), src, 'grid')}")
            return 0

        if args.check:
            extra = metadata_report(src)
            print("metadata: " + (", ".join(extra) if extra else "none besides color profile and DPI"))
            failed = bool(extra)
            for region in regions:
                if region.replace:
                    print(f"  {region.box}: skipped (replacement text cannot be checked for flatness)")
                    continue
                flat = is_flat(image, region.box)
                failed |= not flat
                print(f"  {region.box}: {'flat' if flat else 'NOT FLAT, content may remain'}")
            return 1 if failed else 0

        if not regions and not crop:
            raise UsageError("nothing to do: give --box, --replace, --boxes or --crop")

        if args.preview:
            print(f"preview copy: {write_temp_copy(preview_image(image, regions, crop), src, 'preview')}")
            return 0

        text_color = parse_color(args.text_color)
        redacted, expected = redact(image, regions, fill, args.font, args.font_size, text_color)
        problems = verify_regions(redacted, expected)
        offset = (0, 0)
        if crop:
            crop = clip(crop, redacted.size)
            redacted = redacted.crop(crop)
            offset = crop[:2]
            problems += verify_regions(redacted, expected, offset)
        if problems:
            for p in problems:
                print(f"FAILED: {p}", file=sys.stderr)
            return 1

        dest = Path(args.out) if args.out else src
        if dest.resolve() == src.resolve():
            TEMP_DIR.mkdir(parents=True, exist_ok=True)
            backup = TEMP_DIR / f"{src.stem}-original-{datetime.now():%Y%m%d-%H%M%S}{src.suffix}"
            shutil.copy2(src, backup)
            print(f"original backed up to {backup} (outside the repo; delete it when done)")
        save_clean(redacted, info, dest, fmt, args.quantize)

        # Verify the file as saved.
        with Image.open(dest) as saved:
            saved.load()
            final = saved.copy()
        failed = False
        if args.quantize:
            # Quantizing shifts colors, so check flatness instead of exact pixels.
            # Regions with replacement text were checked exactly before saving.
            for region, (box, _tile) in zip(regions, expected):
                vis = clip((box[0] - offset[0], box[1] - offset[1], box[2] - offset[0], box[3] - offset[1]), final.size)
                if region.replace or vis[2] <= vis[0] or vis[3] <= vis[1]:
                    continue
                if not is_flat(final, vis):
                    print(f"FAILED: region {box} is not flat in the saved file", file=sys.stderr)
                    failed = True
        else:
            for p in verify_regions(final, expected, offset):
                print(f"FAILED: {p}", file=sys.stderr)
                failed = True
        extra = metadata_report(dest)
        if extra:
            print(f"FAILED: metadata left in the saved file: {', '.join(extra)}", file=sys.stderr)
            failed = True
        if failed:
            return 1
        print(f"redacted {len(regions)} region(s){', cropped' if crop else ''}; "
              f"verified, no metadata left: {dest} ({final.size[0]} x {final.size[1]} px)")
        print("Now open the file at 100% and check the whole image for anything the boxes missed.")
        return 0
    except UsageError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
