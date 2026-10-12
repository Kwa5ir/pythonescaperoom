import random
import string
from EscapeRoom import EscapeRoom

def create_level1():
    
    author = "Guybrush Threepwood"
    print("Level 1 created")
    
    secret = "hallo"
    task_messages = [
        """
        Some The
        <img src="static/lochkarten_raetsel.png" id="story-img">
        """

    ]
    story_messages = [ 
        """
        <div class="story-part">
            <p class="story-intro">
                TEXT
            </p>
            <img src="static/room1/room1a.png" id="story-img">
        
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
            </p>
        </div>

        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Vor dir auf dem Boden liegt der zerbrochene Zeitkern
            </p>
            <img src="static/timecristal.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
        </div>
        """
    ]
    status_timecore = [
        """
        <img src="/static/timecristal.png" id="status-img">
        """
    ]

    status_diary = [
        """
        Verwischte Seiten eines Tagebuches, nichts zu lesen.
        """
    ]

    hints = [
        'Path static/lochkarten_raetsel.png'
        '<img src="static/lochkarten_notizzettel.png" id="hint-img">',
        'Lies jede Spalte von oben nach unten.',
        'Loch = 1, kein Loch = 0.',
        
        
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": double_solution, "data": secret, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary } 


### SOLUTIONS ###

def double_solution(secret):
    return secret+secret
