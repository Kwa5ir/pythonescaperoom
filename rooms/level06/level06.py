import random
import string
from .lochkarte import erstelle_lochkarte
from PIL import Image
import numpy as np

IMAGE_PATH = "static/lochkarten_raetsel.png"


def waehle_einen(liste):
    return random.choice(liste)

def create_level6():
    author = "Peter"
    with open("static/diary.txt", "r", encoding="utf-8") as file:
        status_diary = file.readlines()
    print("Level 6 created")

    auswahl = [
        "Zeit-Zug",
        "Bird-of-Prey",
        "Zeitumkehrer",
        "T.A.R.D.I.S.",
        "DMC DeLorean",
        "Telefonzelle"
    ]
    secret = waehle_einen(auswahl)
    erstelle_lochkarte(secret)
    
    
    task_messages = [
        """
        Du findest eine Lochkarte mit einer Notiz

        """

    ]
    story_messages = [ 
        """
        <div class="story-part">
            <p class="story-intro">
                Wieder blitzt es grell auf. Das taube Gefühl in deiner Zunge und deinen Fingerspitzen verschwindet langsam. Noch bevor du die Augen öffnest, hörst du ein tiefes Brummen und das gleichmäßige Surren von Lüftern.
                Als du schließlich die Augen aufschlägst, brauchst du einen Moment, um dich zurechtzufinden. Du richtest dich auf und blickst dich verwirrt um. Wo bin ich denn jetzt schon wieder gelandet?, fragst du dich.
                Der Raum sieht ganz anders aus als der Keller, aus dem ihr gerade verschwunden seid. Überall stehen klobige Geräte mit blinkenden Lämpchen. Daneben liegen Lochkarten und breite Lochstreifen, ordentlich gestapelt neben Notizbüchern und Werkzeug. In der Luft hängt der Geruch von Staub, Metall und heißer Elektronik.

            <img src="static/room6/room6a.png" class="story-img">
            </p>
            
        
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
            </p>
        </div>

        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Du suchst den Raum nach einem Hinweis ab. An der Wand entdeckst du einen Kalender. Das Jahr darauf ist deutlich zu erkennen: 1968.
                „Mist“, murmelst du. „Ein Jahr zu früh für Woodstock – und bis zur Mondlandung dauert’s auch noch.“

                Da fällt dein Blick auf eine Werkbank. Zwischen Kabeln und Messgeräten liegt ein fast vollständiger Zeitkern, Eine Maschine an der Wand sieht der aus dem Keller unheimlich ähnlich sieht. 
                Daneben steckt eine Lochkarte in einem Lesegerät.
            </p>
            <img src="static/lochkarten_raetsel.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
        </div>
        """
    ]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe06.png" id="status-img">
        """
    ]

    diary = [
        "29. Juli - Der heutige Test endete in einem Rückschlag: Die Spule überhitzte, und das Feld brach zusammen. Obwohl ich alles sieben mal geprüft hatte! Trotzdem habe ich einen wichtigen Hinweis entdeckt. Vielleicht muss ich die Feldstärken des Magnetfeldes erneut kalibrieren, bevor ich den nächsten Versuch wage.</br>"
        
    ]
    hints = [
        '<img src="static/lochkarten_notizzettel.png" id="hint-img">',
        'Path static/lochkarten_raetsel.png',
        'Je Spalte die Werte der gelochten Reihen addieren.',
        'Loch = 1, kein Loch = 0.',
        'Die Summe ist ein ASCII-Zeichen',
        'Das Lösungswort wird von zwei Leerspalten angezeigt. bzw. der Roten Linie #9b402e'
        
        
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": image_read, "data": IMAGE_PATH, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary, "diary": diary }


### SOLUTIONS ###



CARD_W = 1800
CARD_H = 760

MESSAGE_LENGTH = 11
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


def image_read(IMAGE_PATH):

    image = Image.open(IMAGE_PATH).convert("L")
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
Q3JlYXRlIGEgZnVuY3Rpb24gd2hpY2ggb3V0cHV0CgpJIHRoaW5rIHRoZSBwcm9ibGVtLCB0byBiZSBxdWl0ZSBob25lc3Qgd2l0aCB5b3UsIGlzIHRoYXQgeW91J3ZlIG5ldmVyIGFjdHVhbGx5IGtub3duIHdoYXQgdGhlIHF1ZXN0aW9uIGlzLg==

"""