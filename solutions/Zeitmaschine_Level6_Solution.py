from PIL import Image
import numpy as np

IMAGE_PATH = "static/lochkarten_raetsel.png"

CARD_W = 1800
CARD_H = 760

ROWS = 8

CELL_W = 16
CELL_H = 38
COL_GAP = 3
ROW_GAP = 5

TOP = 190
COLS = 80

GRID_W = COLS * CELL_W + (COLS - 1) * COL_GAP
GRID_X = (CARD_W - GRID_W) // 2
GRID_Y = TOP


def run(data):
    image = Image.open(data).convert("L")
    pixels = np.asarray(image)

    if pixels.shape[1] < CARD_W or pixels.shape[0] < CARD_H:
        raise ValueError(
            f"Das Bild ist {pixels.shape[1]}×{pixels.shape[0]} Pixel groß; "
            f"erwartet werden mindestens {CARD_W}×{CARD_H}."
        )

    decoded = []
    consecutive_empty_cols = 0

    for col in range(COLS):
        value = 0
        column_has_hole = False

        for row in range(ROWS):
            x = GRID_X + col * (CELL_W + COL_GAP)
            y = GRID_Y + row * (CELL_H + ROW_GAP)

            # Mittelpunkt der Zelle prüfen.
            center_x = x + CELL_W // 2
            center_y = y + CELL_H // 2

            # Dunkel = Loch = 1; hell = kein Loch = 0.
            bit = 1 if pixels[center_y, center_x] < 100 else 0

            
            if bit:
                column_has_hole = True
            # Die Bits stehen von oben nach unten für 128, 64, ..., 1.
            value += bit * (1 << (ROWS - 1 - row))

        if not column_has_hole:
            consecutive_empty_cols += 1
            if consecutive_empty_cols == 2:
                break
        else:
            consecutive_empty_cols = 0
            decoded.append(chr(value))
    
    return "".join(decoded)
    































"""
WmVpdC1adWcgIC0gWnVy/GNrIGluIGRpZSBadWt1bmZ0IDIKQmlyZC1vZi1QcmV5IC0gU3RhciBUcmVrClplaXR1bWtlaHJlciAtIEhhcnJ5IFBvdHRlcgpULkEuUi5ELkkuUy4gLSBEb2N0b3IgV2hvCkRNQyBEZUxvcmVhbiAtIFp1cvxjayBpbiBkaWUgWnVrdW5mdCAKVGVsZWZvbnplbGxlIC0gQmlsbCB1bmQgVEVE
"""