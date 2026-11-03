import random
from EscapeRoom import EscapeRoom

BILD = "static/room5/room5a.png"   # das Wanduhrbild
NUMMERN = [8, 3, 12]             # die Zahlen aus Zeitstufe 4 

def rueckwaerts(text):
    return text[::-1]

def create_level5():
    author = "Julia"
    with open("static/diary.txt", "r", encoding="utf-8") as file:
        status_diary = file.readlines()
    bergmann_sprueche = {
        8: "ZIELKOORDINATE GEFUNDEN",
        3: "RUECKKEHR NICHT MOEGLICH",
        12: "FEHLENDER ZEITANKER: 1968",
    }
    falsche_sprueche = ["WETTER STABIL", "SIGNAL SCHWACH", "FREQUENZ GESTOERT",
                        "ENDE DER UEBERTRAGUNG", "KEIN EMPFANG", "BATTERIE LEER"]

    funksprueche = []
    for nr in range(1, 16):
        if nr in bergmann_sprueche:
            text = bergmann_sprueche[nr]
        elif random.randint(1, 3) == 1:
            text = f"ZEITANKER: {random.randint(1951, 1999)}" 
        else:
            text = random.choice(falsche_sprueche)
        funksprueche.append(f"{nr};{rueckwaerts(text)}")
 
    random.shuffle(funksprueche)
 
    versteck = "\n".join(funksprueche).encode("utf-8")
 
    with open(BILD, "rb") as datei:
        bild = datei.read()
 
    data = bild + versteck
 
    task_messages = [
        """
        <p>Im Funkzimmer hängt ein Foto des alten Labors. Es zeigt nur eine Wand mit einer Uhr.</p>
        <img src="static/room5/labor_1950.png" id="story-img">
        <p>Auf der Rückseite steht in Bergmanns Handschrift:</p>
        <p><i>
            Was wie ein Bild aussieht, kann auch ein Behälter sein.<br>
            Suche hinter dem sichtbaren Teil.<br>
            Der Funker sendete rückwärts, damit niemand mithört.
        </i></p>
        """,
        """
        <p>Du erhältst die Bilddatei als <b>Bytes</b>. Hinter dem eigentlichen Bild sind Funksprüche versteckt,
        jeweils im Format <code>Nummer;Text</code>.</p>
        <p>Nicht jeder Funkspruch stammt von Bergmann. Erinnere dich an die Zahlen aus der Uhrwerk-Kammer.</p>
        <p>Schreibe eine Funktion, die den <b>fehlenden Zeitanker</b> (eine Jahreszahl) zurückgibt.</p>
        """
    ]
 
    story_messages = [
        """
        <div class="story-part">
            <p class="story-intro">
                Die Maschine bringt mich ins Jahr 1950. Ich stehe in einem verlassenen Funkzimmer.
                Staub liegt auf den Geräten, die Kopfhörer hängen noch am Haken.
                An der Wand hängt ein Foto des Labors meines Urgroßvaters.
            </p>
            <img src="static/room5/room5a.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>
            </p>
        </div>
 
        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Das Foto zeigt nur eine Wand mit einer Uhr. Doch die Datei ist viel größer, als sie sein müsste.
                Irgendetwas ist darin versteckt.
            </p>
            <img src="static/room5/room5b.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
        </div>
        """
    ]
 
    status_timecore = [
        """
        <img src="/static/timecore/timecoe05.png" id="status-img">
        """
    ]
 
    diary = [
        """
        Ich habe entdeckt, dass jeder Sprung einen Teil meiner Erinnerung verändert.
        Wenn du zurückkehren willst, musst du dich an die ursprüngliche Reihenfolge halten.
        """
    ]
 
    hints = [
        'Ein PNG-Bild endet immer mit dem Wort IEND und 4 Prüf-Bytes. Was danach kommt, zeigt kein Bildprogramm an.',
        'Jede Zeile ist ein Funkspruch im Format Nummer;Text. Der Text wurde rückwärts gefunkt.',
        'Nur die Funksprüche 8, 3 und 12 stammen von Bergmann. Vorsicht vor falschen Zeitankern!',
    ]

    
    return {"task_messages": task_messages, "hints": hints, "solution_function": png_solution, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary, "diary": diary }


### SOLUTIONS ###

def png_solution(data):
    ende_bild = data.find(b"IEND") + 8
    versteck = data[ende_bild:].decode("utf-8")
    funksprueche = {}

    for zeile in versteck.split("\n"):
        nr, text = zeile.split(";")
        funksprueche[int(nr)] = rueckwaerts(text)

    nachricht = []
    for nr in NUMMERN:
        nachricht.append(funksprueche[nr])
    return nachricht[-1].split(": ")[1]
