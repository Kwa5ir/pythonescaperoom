import random
from EscapeRoom import EscapeRoom

class Zeitmaschine(EscapeRoom):

    def __init__(self):
        super().__init__()
        self.set_metadata("Julia, Peter, Sebastian", __name__)
        #self.add_level(self.create_level1())
        self.add_level(self.create_level2())
        self.add_level(self.create_level3())
        self.add_level(self.create_level4())
        #self.add_level(self.create_level5())
        #self.add_level(self.create_level6())
        self.add_level(self.create_level7())
        #self.add_level(self.create_LevelN)
        

### LEVELS ###

    def create_level2(self):
        zufallswerte = []
        for i in range (30):
            c = random.randint(5, 95)
            str_c = str(c) + " Hz"
            zufallswerte.append(str_c)
        zufallswerte.append("70 Hz")
        zufallswerte.append("20 Hz")
        random.shuffle(zufallswerte)

        data = zufallswerte

        story_messages = [
            "Die Zeitmaschine zeigt das Jahr 1899. Anscheinend seid ihr ",
            "in der Werkstatt eures Urgroßvaters, damals noch ein junger Erfinder, gelandet.",
            "Auf einer Bank liegt sein aufgeschlagenes Messheft. Es handelt sich offenbar um",
            "Frequenzmessungen an der Zeitspule.",
            "_________________________________________________________________________________________________",
            " · ".join(data),
            "_________________________________________________________________________________________________",
            ]

        task_messages = [            
            "Am Rand der letzten Seite steht eine Notiz:",
            "<b>'Die Spule läuft nur ruhig, wenn der Messwert größer als 20 und kleiner als 70 ist.",
            "Alles andere sind Störungen. Den Durchschnitt der ruhigen Werte in die Spule eingeben.'</b>", 
            "Ihr stellt fest, dass in das Eingabefeld keine Nachkommastellen eingegeben werden können.",
            "Es muss sich also um einen abgerundeten Messwert handeln."
            ]
        hints = [
            "Eine Zahl mit Einheit ist für den Rechner erstmal nur Text.",
            "20 und 70 selbst sind keine ruhigen Werte.",
            "Ganzzahlig teilen: // statt /"
        ]

        return {"task_messages": task_messages, "hints": hints, "solution_function": self.mittel_messwert, "data": data, "story_messages": story_messages}




    def create_level3(self):
        data = [
        "[17.04.1912] SECRET: E",
        "[03.03.1912] INFO: Zeitspule kalibriert",
        "[21.03.1912] SECRET: T",
        "[09.03.1912] ERROR: SECRET-Modul nicht gefunden",
        "[24.02.1912] SECRET: E",
        "[19.02.1912] ERROR: Spannung zu niedrig",
        "[14.02.1912] SECRET: Z",
        "[04.03.1912] DEBUG: Resonanz bei 44 Hz",
        "[31.05.1912] SECRET: N",
        "[01.03.1912] INFO: DeLorean noch nicht verfügbar",
        "[27.04.1912] SECRET: R",
        "[07.03.1912] WARN: Gehäuse überhitzt",
        "[18.03.1912] SECRET: I",
        "[15.05.1912] DEBUG: Protokoll gesichert",
        "[04.04.1912] SECRET: K",
        "[12.02.1912] INFO: Messreihe abgeschlossen",
        "[03.03.1912] DEBUG: secret: x",
        ]
        
        story_messages = [
            "Die Zeitmaschine zeigt das Jahr 1912. Ihr befindet euch in einem verlassenen Bahnhof,",
            "welcher zu einem notdürftigen Labor umgebaut wurde.",
            "Plötzlich fängt die Zeitmaschine an, euch verschiedene Log-Einträge anzuzeigen:",
            "_________________________________________________________________________________________________",
            "<br>".join(data),
            "_________________________________________________________________________________________________",
        ]
        
        task_messages = [
            "Ihr müsst die notwendigen Log-Einträge filtern um an das Lösungswort zu kommen."
        ]

        hints = [
            "Nicht jede Zeile erzählt die Wahrheit.",
            "Achtet auf das Datum der Einträge."
        ]

        return {"task_messages": task_messages, "hints": hints, "solution_function": self.found_SECRET, "data": data, "story_messages": story_messages}


    def create_level4(self):
        gitter = [
        [3, 7, 5, 1, 9, 8, 4, 6, 2],
        [8, 1, 9, 4, 6, 2, 7, 5, 3],
        [2, 4, 6, 7, 5, 3, 1, 9, 8],
        [6, 3, 4, 8, 7, 5, 2, 1, 9],
        [5, 8, 7, 2, 1, 9, 3, 4, 6],
        [9, 2, 1, 3, 4, 6, 8, 7, 5],
        [4, 5, 3, 9, 8, 7, 6, 2, 1],
        [7, 9, 8, 6, 2, 1, 5, 3, 4],
        [1, 6, 2, 5, 3, 4, 9, 8, 7],]

        zeile = random.randint(0, 8)
        spalte = random.randint(0, 8)
        alter_wert = gitter[zeile][spalte]
        erlaubte_werte = []
        for i in range(1, 10):
            if i != alter_wert:
                erlaubte_werte.append(i)
        neuer_wert = random.choice(erlaubte_werte)
        gitter[zeile][spalte] = neuer_wert

        data = gitter

        story_messages = [
         "Platzhalter",
        ]

        task_messages = ["Platzhalter"]

        hints = ["Platzhalter"]
        
        return {"task_messages": task_messages, "hints": hints, "solution_function": self.finde_defekt, "data": data, "story_messages": story_messages}

    def create_level7(self):
        data = ["friedrich_bergmann", "zeitschleife", "Forschungsnotizen", "Zeitkern", "Energiequelle", "nullzeiger", "Tachyonen", "Rückkehrprotokoll", "Familie", "energiefluss", "fluxkompensator"]

        story_messages = [
        "Ihr seid nun im letzten Labor des Urgroßvaters gelandet. Die Zeitmaschine zeigt das Jahr 1977.",
        "Auf einem verdreckten Terminal stehen mehrere Begriffe:",
        "(die Dateien des Urgroßvaters sind groß- und die Systemeinträge kleingeschrieben)",
        "_________________________________________________________________________________________________",
        "<br>".join(data),
        "_________________________________________________________________________________________________",
        ]
        
        task_messages= [
        "Gib die Dateinamen als Liste zurück, in der Reihenfolge, in der sie auf dem Terminal stehen.",
        "An der Seite des Terminals entdeckt ihr außerdem noch ein komisches Zeichen '>X'.",
        ]
        hints = [
        "Der Großvater hatte euch auch früher etwas von römischen Zahlen erzählt.",
        "> = Größer als"
        ]
        return {"task_messages": task_messages, "hints": hints, "solution_function": self.found_words, "data": data, "story_messages": story_messages}

  
### SOLUTIONS ###
#Level2
    def mittel_messwert(self, data):
        summe = 0
        anzahl = 0
        for wert in data:
            messwert = int(wert.split(" ")[0])
            if messwert > 20 and messwert < 70:
                summe += messwert
                anzahl += 1
        mittelwert = summe // anzahl
        return mittelwert
          
#Level3
    def found_SECRET(self, data):
        buchstaben = {}
        for log in data:
            log_new = log.split("] ")
            if log_new[1].startswith("SECRET:"):
                log_datum = log.split("[")[1].split("]")[0]
                datum_teile = log_datum.split(".")
                tag = int(datum_teile[0])
                monat = int(datum_teile[1])
                key = tag + monat * 100
                buchstaben[key] = log[-1]
        ergebnis = ""
        for monat in range(1, 13):
            for tag in range(1,32):
                key = tag + monat * 100
                if key in buchstaben:
                    ergebnis += buchstaben[key]
        return ergebnis
    
#Level4
    def finde_defekt(self, data):
        for z in range(9):
            for s in range(9):
                aktueller_wert = data[z][s]
                zeile_doppelt = data[z].count(aktueller_wert) > 1
                werte_aus_spalte = []
                for row in data:
                    werte_aus_spalte.append(row[s])
                spalte_doppelt = werte_aus_spalte.count(aktueller_wert) > 1
                werte_aus_block = []
                start_zeile = z // 3 * 3
                start_spalte = s // 3 * 3
                for i in range(start_zeile, start_zeile + 3):
                    for j in range(start_spalte, start_spalte + 3):
                        werte_aus_block.append(data[i][j])
                block_doppelt = werte_aus_block.count(aktueller_wert) > 1
                if zeile_doppelt and spalte_doppelt and block_doppelt:
                    return [z+1, s+1]
                

#Level7
    def found_words(self, data):
        solution_words = []
        for word in data:
            if word[0].isupper() and len(word) > 10:
                solution_words.append(word)
        return solution_words

