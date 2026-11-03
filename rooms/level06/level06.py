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
        "SJdfsldjh4354lk5",
        "sdj4h5li",
        "k35hk345h",
        "354uh4l6"
    ]
    secret = waehle_einen(auswahl)
    erstelle_lochkarte(secret)
    
    
    task_messages = [
        """
        Du findest eine Lochkarte mit einer Notiz
        <img src="static/lochkarten_raetsel.png" id="story-img">
        """

    ]
    story_messages = [ 
        """
        <div class="story-part">
            <p class="story-intro">
                TEXT
            </p>
            <img src="static/room6/room6a.png" class="story-img">
        
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
            </p>
        </div>

        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Vor dir auf dem Boden liegt der zerbrochene Zeitkern
            </p>
            <img src="static/timecristal.png"  class="story-img">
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
        TBD neun
        """
    ]
    hints = [
        'Path static/lochkarten_raetsel.png'
        '<img src="static/lochkarten_notizzettel.png" id="hint-img">',
        'Lies jede Spalte von oben nach unten.',
        'Loch = 1, kein Loch = 0.',
        
        
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": double_solution, "data": secret, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary, "diary": diary }


### SOLUTIONS ###

def double_solution(secret):
    return secret+secret





"""
Q3JlYXRlIGEgZnVuY3Rpb24gd2hpY2ggb3V0cHV0CgpJIHRoaW5rIHRoZSBwcm9ibGVtLCB0byBiZSBxdWl0ZSBob25lc3Qgd2l0aCB5b3UsIGlzIHRoYXQgeW91J3ZlIG5ldmVyIGFjdHVhbGx5IGtub3duIHdoYXQgdGhlIHF1ZXN0aW9uIGlzLg==

"""