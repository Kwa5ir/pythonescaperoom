import random
import string
from .lochkarte import erstelle_lochkarte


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

            </p>
            <img src="static/room6/room6a.png" class="story-img">
        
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
        """
        TBD
        """
    ]
    hints = [
        'Path static/lochkarten_raetsel.png'
        '<img src="static/lochkarten_notizzettel.png" id="hint-img">',
        'Je Spalte die Werte der gelochten Reihen addieren.',
        'Loch = 1, kein Loch = 0.',
        'Die Summe ist ein ASCII-Zeichen'
        
        
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": double_solution, "data": secret, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary, "diary": diary }


### SOLUTIONS ###

def double_solution(secret):
    return secret+secret





"""
Q3JlYXRlIGEgZnVuY3Rpb24gd2hpY2ggb3V0cHV0CgpJIHRoaW5rIHRoZSBwcm9ibGVtLCB0byBiZSBxdWl0ZSBob25lc3Qgd2l0aCB5b3UsIGlzIHRoYXQgeW91J3ZlIG5ldmVyIGFjdHVhbGx5IGtub3duIHdoYXQgdGhlIHF1ZXN0aW9uIGlzLg==

"""