from PIL import Image, ImageDraw, ImageFont
import random


def erstelle_lochkarte(text, output="static/lochkarten_raetsel.png", cols=80):
    """Erstellt eine Lochkarten-Grafik aus ASCII-Text."""
    try:
        data = text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("Der Text darf nur ASCII-Zeichen enthalten.") from exc

    if len(data) > cols:
        raise ValueError(f"Der Text ist zu lang: maximal {cols} ASCII-Zeichen.")

    weights = [128, 64, 32, 16, 8, 4, 2, 1]
    rows = len(weights)

    card_w, card_h = 1800, 760
    top = 190
    cell_w, cell_h = 16, 38
    col_gap, row_gap = 3, 5

    def load_font(size):
        for name in ("DejaVuSans.ttf", "arial.ttf", "LiberationSans-Regular.ttf"):
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                pass
        return ImageFont.load_default()

    def encode_character(value):
        return [(value >> shift) & 1 for shift in range(7, -1, -1)]

    grid_w = cols * cell_w + (cols - 1) * col_gap
    grid_h = rows * cell_h + (rows - 1) * row_gap

    grid_x = (card_w - grid_w) // 2
    grid_y = top

    if grid_x < 55 or grid_x + grid_w > card_w - 55:
        raise ValueError("Das Raster passt nicht auf die Karte.")
    if grid_y + grid_h > card_h - 80:
        raise ValueError("Das Raster passt nicht auf die Karte.")

    image = Image.new("RGB", (card_w, card_h), "#eadfbe")
    draw = ImageDraw.Draw(image)

    title_font = load_font(30)
    text_font = load_font(19)
    small_font = load_font(14)

    draw.rounded_rectangle(
        (25, 25, card_w - 25, card_h - 25),
        radius=24,
        outline="#806f4f",
        width=4,
    )

    draw.text((70, 48), "ARCHIVKARTE 1924", fill="#493e2b", font=title_font)
    draw.text(
        (70, 95),
        "Loch = 1   |   Leer = 0   |   Werte je Spalte addieren",
        fill="#493e2b",
        font=text_font,
    )

    # Gewichte links neben den Lochreihen
    for row, weight in enumerate(weights):
        y = grid_y + row * (cell_h + row_gap)
        draw.text((grid_x - 48, y + 10), str(weight), fill="#493e2b", font=small_font)

    # Spaltennummern
    for col in range(cols):
        x = grid_x + col * (cell_w + col_gap)
        draw.text((x, grid_y - 25), f"{col + 1:02}", fill="#493e2b", font=small_font)

    # Raster und Löcher
    rng = random.Random(42)

    for col in range(cols):
        x = grid_x + col * (cell_w + col_gap)

        for row in range(rows):
            y = grid_y + row * (cell_h + row_gap)

            draw.ellipse(
                (x, y, x + cell_w, y + cell_h),
                fill="#dfd2ad",
                outline="#c6b891",
                width=1,
            )

            punched = False

            if col < len(data):
                bits = encode_character(data[col])
                punched = bool(bits[row])
            elif col >= len(data) + 2 and rng.random() < 0.10:
                punched = True

            if punched:
                draw.ellipse(
                    (x + 3, y + 3, x + cell_w - 3, y + cell_h - 3),
                    fill="#302a20",
                )

    # Trennlinie nach der Nachricht
    separator_x = grid_x + len(data) * (cell_w + col_gap) - col_gap // 2
    draw.line(
        (separator_x, grid_y - 5, separator_x, grid_y + grid_h + 5),
        fill="#9b402e",
        width=3,
    )

    draw.text(
        (70, card_h - 55),
        "Je Spalte die Werte der gelochten Reihen addieren. "
        "Die Summe ist ein ASCII-Zeichen.",
        fill="#493e2b",
        font=small_font,
    )

    image.save(output)