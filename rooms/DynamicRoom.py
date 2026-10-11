import random
import string
from EscapeRoom import EscapeRoom
from functions.lochkarte import erstelle_lochkarte

class DynamicRoom(EscapeRoom):

    def __init__(self):
        super().__init__()
        self.set_metadata("Markus", __name__)
        #self.add_level(self.create_level1())
        #self.add_level(self.create_level2())
        #self.add_level(self.create_level3())

        self.add_level(self.create_level1)

    ### LEVELS ###

    def create_level1(self):
        print("Level 1 created")
        erstelle_lochkarte("Level 1 created")

        secret = "hallo"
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
                    Als das Licht erlischt, finde ich mich in einer völlig anderen Umgebung wieder.
                    Der Keller ist verschwunden. Stattdessen stehe ich in einer alten Werkstatt.
                    Überall liegen Pläne, Werkzeuge und Bauteile herum. Durch die Fenster fällt
                    das Licht eines sonnigen Tages, und auf einem Kalender entdecke ich das Datum: 1924.
                </p>
                <img src="static/room1/room1a.png" class="story-img">
                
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
        hints = [
            'Path static/lochkarten_raetsel.png',
            '<img src="static/lochkarten_notizzettel.png" id="hint-img">',
            'Lies jede Spalte von oben nach unten.',
            'Loch = 1, kein Loch = 0.',
            
            
        ]
        return {"task_messages": task_messages, "hints": hints, "solution_function": self.double_solution, "data": secret, "story_messages": story_messages}


    ### SOLUTIONS ###

    def double_solution(self, secret):
        return secret+secret
