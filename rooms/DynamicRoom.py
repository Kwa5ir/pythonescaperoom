import random
import string
from EscapeRoom import EscapeRoom


class DynamicRoom(EscapeRoom):

    def __init__(self):
        super().__init__()
        self.set_metadata("Markus", __name__)
        #self.add_level(self.create_level1())
        #self.add_level(self.create_level2())
        #self.add_level(self.create_level3())

        self.add_level(self.create_level1)
        self.add_level(self.create_level2)
        self.add_level(self.create_level3)

    ### LEVELS ###

    def create_level1(self):
        print("Level 1 created")
        secret = "hallo"
        task_messages = [
            "Level 1"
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
                <img src="static/room1/room1a.png" id="story-img">
            </div>
            """
        ]
        hints = [
            "Nichts"
        ]
        return {"task_messages": task_messages, "hints": hints, "solution_function": self.double_solution, "data": secret, "story_messages": story_messages}

    def create_level2(self):
        print("Level 2 created")
        last_solution = self.get_last_solution()
        task_messages = [
            "Level 2"
        ]
        hints = [
            "Nichts"
        ]
        return {"task_messages": task_messages, "hints": hints, "solution_function": self.double_solution, "data": last_solution}

    def create_level3(self):
        print("Level 3 created")
        last_solution = self.get_last_solution()
        task_messages = [
            "Level 3"
        ]
        hints = [
            "Nichts"
        ]
        return {"task_messages": task_messages, "hints": hints, "solution_function": self.double_solution, "data": last_solution}

    ### SOLUTIONS ###

    def double_solution(self, secret):
        return secret+secret
