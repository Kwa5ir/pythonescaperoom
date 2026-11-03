import random
from EscapeRoom import EscapeRoom
from level01.level01 import create_level1
from level02.level02 import create_level2
from level03.level03 import create_level3
from level04.level04 import create_level4
from level05.level05 import create_level5
from level06.level06 import create_level6
from level07.level07 import create_level7

### Diary Entries
text = """Verwischte Seiten eines Tagebuches, kaum etwas ist etwas zu erkennen.
Nur ganz schwach, kann ich zahlen oder symbole festellen.
Was hat das wohl damit aufsich?"""
with open("static/diary.txt", "w", encoding="utf-8") as file:
    file.write(text)

class Zeitmaschine(EscapeRoom):

    def __init__(self):
        super().__init__()
        self.set_metadata("Team HH04", __name__)
        self.add_level(create_level1)
        self.add_level(create_level2)
        self.add_level(create_level3)
        self.add_level(create_level4)
        self.add_level(create_level5)
        self.add_level(create_level6)
        self.add_level(create_level7)

### LEVELS ###
