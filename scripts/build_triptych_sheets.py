#!/usr/bin/env python3
"""
build_triptych_sheets.py

Packs each three-panel OniFanz triptych in Wildy's Hideaway into one image, so the
world downloads one sheet per triptych instead of three separate images (VRChat
allows one image download every five seconds).

Each panel is fitted to 678 x 1004 pixels and given a 2-pixel border copied from
its own edge pixels, so neighbouring panels never bleed into each other. The three
cells sit side by side, left to right, making a 2046 x 1008 sheet.

The world's SoftHavenTriptychBuilder uses the same layout to pick each panel's part
of the sheet, so change both together. To change a picture, replace the single image
in image-pool/special-posters/OniFanz/ and rebuild; the file names below must match.

Run from the repository root:
    python3 scripts/build_triptych_sheets.py
"""

import os
import sys

from PIL import Image, ImageOps

SOURCE_DIR = 'image-pool/special-posters/OniFanz'
OUTPUT_DIR = 'vrc/wildys-hideaway/triptychs'

# Left, centre, right, as they hang in the games room.
SHEETS = {
    'north.png': [
        'PORT_Evening_date_final_of.png',
        'LAND_Ara_beach_of2.png',
        'PORT_Liora_Whisperwind_OF.png',
    ],
    'west.png': [
        'PORT_beach_sit_of.png',
        'LAND_samantha_resize.png',
        'PORT_Easter_Ari_OF2.png',
    ],
}

PANEL_W = 678
PANEL_H = 1004
GUTTER = 2
CELL_W = PANEL_W + 2 * GUTTER
CELL_H = PANEL_H + 2 * GUTTER


def build_cell(path):
    """Fit one picture to the panel size and extend its edge pixels into the gutter."""
    with Image.open(path) as source:
        panel = ImageOps.fit(source.convert('RGB'), (PANEL_W, PANEL_H), Image.LANCZOS)

    cell = Image.new('RGB', (CELL_W, CELL_H))
    cell.paste(panel, (GUTTER, GUTTER))
    left = panel.crop((0, 0, 1, PANEL_H)).resize((GUTTER, PANEL_H))
    right = panel.crop((PANEL_W - 1, 0, PANEL_W, PANEL_H)).resize((GUTTER, PANEL_H))
    cell.paste(left, (0, GUTTER))
    cell.paste(right, (GUTTER + PANEL_W, GUTTER))
    top = cell.crop((0, GUTTER, CELL_W, GUTTER + 1)).resize((CELL_W, GUTTER))
    bottom = cell.crop((0, GUTTER + PANEL_H - 1, CELL_W, GUTTER + PANEL_H)).resize((CELL_W, GUTTER))
    cell.paste(top, (0, 0))
    cell.paste(bottom, (0, GUTTER + PANEL_H))
    return cell


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    missing = [name for names in SHEETS.values() for name in names
               if not os.path.isfile(os.path.join(SOURCE_DIR, name))]
    if missing:
        print('Missing source images: ' + ', '.join(missing), file=sys.stderr)
        return 1

    for sheet_name, names in SHEETS.items():
        sheet = Image.new('RGB', (CELL_W * len(names), CELL_H))
        for index, name in enumerate(names):
            sheet.paste(build_cell(os.path.join(SOURCE_DIR, name)), (index * CELL_W, 0))
        out = os.path.join(OUTPUT_DIR, sheet_name)
        sheet.save(out, optimize=True)
        print(f'{out}: {sheet.width} x {sheet.height}, {os.path.getsize(out)} bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
