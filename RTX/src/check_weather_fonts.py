"""Check the local weather controls against the glyphs inside each WOFF2 file.

Run with Python + fonttools[woff].  Optional argument: the assets/ directory.
This is a development check only. The game does not need Python.
"""

import argparse
import ast
from pathlib import Path
import re
import sys

from fontTools.ttLib import TTFont


def weather_chars(script, locale):
    # Match the text arrays without evaluating application code. Include the
    # hotkey, close icon, status separator, and dynamic percentage readouts.
    match = re.search(r"const\s+titles\s*=\s*\{(.*?)\}\s*;", script, re.S)
    labels = match and re.search(r"\b" + locale + r"\s*:\s*(\[.*?\])", match[1], re.S)
    if not labels:
        raise ValueError(f"Missing weather text for {locale}")
    values = ast.literal_eval(labels[1])
    if len(values) < 18 or not all(isinstance(s, str) and s.strip() for s in values):
        raise ValueError(f"Invalid weather labels for {locale}")
    return set("".join(values) + " B\u3000·×0123456789%")


def check(assets):
    script = (assets / "climate.js").read_text(encoding="utf-8")
    failed = False
    for locale, region in (("zh", "CN"), ("tw", "TW"), ("ja", "JP")):
        name = f"weather-{locale}.woff2"
        required = weather_chars(script, locale)
        with TTFont(assets / "kanazawa" / name) as font:
            cmap = font.getBestCmap()
            missing = sorted(c for c in required if cmap.get(ord(c), ".notdef") == ".notdef")
            axes = {axis.axisTag: axis for axis in font["fvar"].axes}
            weight = axes.get("wght")
            if font.flavor != "woff2" or font["name"].getDebugName(1) != f"WalkWeather{region}":
                raise ValueError(f"{name} has the wrong format or regional family")
            if not weight or weight.minValue > 200 or weight.maxValue < 900:
                raise ValueError(f"{name} does not cover weights 200-900")
        if missing:
            codes = ", ".join(f"{c} (U+{ord(c):04X})" for c in missing)
            print(f"{name} missing {codes}", file=sys.stderr)
            failed = True
        else:
            print(f"{name}: all {len(required)} required characters present")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assets", type=Path, nargs="?",
                        default=Path(__file__).absolute().parents[2] / "HasuCampus/data/assets")
    sys.exit(check(parser.parse_args().assets))
