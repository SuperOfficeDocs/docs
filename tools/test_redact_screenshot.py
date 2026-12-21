"""Pytest tests for tools/redact-screenshot.py (#530).

Run: pytest tools/test_redact_screenshot.py
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest
from PIL import Image, ImageDraw, PngImagePlugin

TOOLS_DIR = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("redact_screenshot", TOOLS_DIR / "redact-screenshot.py")
mod = importlib.util.module_from_spec(spec)
sys.modules["redact_screenshot"] = mod
spec.loader.exec_module(mod)


@pytest.fixture(autouse=True)
def temp_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "TEMP_DIR", tmp_path / "temp")


def make_shot(path: Path, with_metadata: bool = True) -> Path:
    """A white screenshot with black 'text' bars and a text chunk naming a person."""
    im = Image.new("RGB", (300, 120), "white")
    draw = ImageDraw.Draw(im)
    draw.text((20, 20), "Jane Example jane@corp.test", fill="black")
    draw.rectangle([20, 60, 200, 75], fill=(30, 30, 30))
    info = PngImagePlugin.PngInfo()
    if with_metadata:
        info.add_text("Author", "Jane Example")
        info.add_text("Comment", "jane@corp.test")
    im.save(path, pnginfo=info, dpi=(144, 144))
    return path


def test_box_is_flat_house_grey_and_metadata_removed(tmp_path):
    shot = make_shot(tmp_path / "shot.png")
    assert mod.main([str(shot), "--box", "15,15,250,35"]) == 0
    with Image.open(shot) as im:
        assert im.convert("RGB").crop((15, 15, 250, 35)).getcolors() == [(235 * 20, mod.HOUSE_GREY)]
        assert "Author" not in im.info and "Comment" not in im.info
        assert round(im.info["dpi"][0]) == 144
    assert any((tmp_path / "temp").glob("shot-original-*.png"))


def test_replace_writes_text_and_no_original_pixels(tmp_path):
    shot = make_shot(tmp_path / "shot.png")
    out = tmp_path / "out.png"
    assert mod.main([str(shot), "--replace", "15,15,250,35", "user@example.com", "--out", str(out)]) == 0
    with Image.open(out) as im:
        region = im.convert("RGB").crop((15, 15, 250, 35))
        assert len(region.getcolors(10000)) > 1  # text was drawn
    assert not any((tmp_path / "temp").glob("*-original-*"))  # --out leaves the source alone


def test_auto_fill_uses_surrounding_colour(tmp_path):
    shot = make_shot(tmp_path / "shot.png")
    assert mod.main([str(shot), "--box", "15,55,210,80", "--fill", "auto"]) == 0
    with Image.open(shot) as im:
        assert im.convert("RGB").getpixel((100, 67)) == (255, 255, 255)


def test_crop_and_json_spec(tmp_path):
    shot = make_shot(tmp_path / "shot.png")
    spec_file = tmp_path / "spec.json"
    spec_file.write_text(json.dumps({"crop": [10, 10, 260, 90], "fill": "#FF0000",
                                     "boxes": [{"box": [15, 15, 250, 35]}]}))
    assert mod.main([str(shot), "--boxes", str(spec_file), "--quantize"]) == 0
    with Image.open(shot) as im:
        assert im.size == (250, 80)
        assert im.convert("RGB").getpixel((10, 10)) == (255, 0, 0)


def test_check_reports_not_flat_and_metadata(tmp_path, capsys):
    shot = make_shot(tmp_path / "shot.png")
    assert mod.main([str(shot), "--check", "--box", "15,15,250,35"]) == 1
    out = capsys.readouterr().out
    assert "NOT FLAT" in out and "Author" in out


def test_check_passes_after_redaction(tmp_path):
    shot = make_shot(tmp_path / "shot.png")
    assert mod.main([str(shot), "--box", "15,15,250,35"]) == 0
    assert mod.main([str(shot), "--check", "--box", "15,15,250,35"]) == 0


def test_grid_and_preview_leave_file_unchanged(tmp_path):
    shot = make_shot(tmp_path / "shot.png")
    before = shot.read_bytes()
    assert mod.main([str(shot), "--grid"]) == 0
    assert mod.main([str(shot), "--box", "15,15,250,35", "--preview"]) == 0
    assert shot.read_bytes() == before
    assert len(list((tmp_path / "temp").glob("*.png"))) == 2


@pytest.mark.parametrize("args", [["--box", "1,2,3"], ["--box", "50,50,10,10"], ["--box", "400,400,500,500"],
                                  ["--fill", "pink", "--box", "1,1,5,5"], []])
def test_usage_errors(tmp_path, args):
    shot = make_shot(tmp_path / "shot.png")
    assert mod.main([str(shot), *args]) == 2


def test_rgba_image_keeps_alpha(tmp_path):
    path = tmp_path / "alpha.png"
    Image.new("RGBA", (50, 50), (0, 0, 0, 0)).save(path)
    assert mod.main([str(path), "--box", "10,10,20,20"]) == 0
    with Image.open(path) as im:
        assert im.mode == "RGBA"
        assert im.getpixel((15, 15)) == (*mod.HOUSE_GREY, 255)
        assert im.getpixel((5, 5))[3] == 0
