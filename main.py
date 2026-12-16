#!/usr/bin/env python3
"""Kitchen Candle entry.

Writes the final recipe text (<= 1000 characters) to /output/entry.txt,
creating the output directory first if it does not exist yet.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

TEXT = """Mahogany Teakwood-Inspired Kitchen Candle
An original beginner blend from the public notes only: rich mahogany, black teakwood, dark oak, frosted lavender — not the proprietary formula.
Makes one 280 ml jar, 75 mm wide. Weigh 200 g soy wax flakes and 16 g fragrance oil (8% of wax weight): 6.5 g rich mahogany, 5 g black teakwood, 3 g dark oak, 1.5 g frosted lavender. Total fill 216 g. Wick: one 1.5 g pre-tabbed CD-12 cotton wick, centred and stuck down.
1. Melt wax in a double boiler to 80°C (176°F); never boil.
2. Off heat, cool to 68°C (154°F), add fragrance, stir slowly 2 minutes.
3. Cool to 57°C (135°F); pour slowly into the warmed jar, tap out bubbles, re-centre wick.
4. Cool undisturbed 24 hours, cap, cure 10-14 days; trim wick to 6 mm.
Maker note: expect a full melt pool in 2-3 hours; if it tunnels, wick up one size next batch.
Safety: burn max 4 hours on a heatproof surface away from drafts, never unattended, and stop when 12 mm of wax remains.
"""


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
