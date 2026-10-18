import random


### LEVELS ###

def create_level2():
    author = "Peter"
    zufallswerte = []
    for i in range (30):
        c = random.randint(5, 95)
        str_c = str(c) + " Hz"
        zufallswerte.append(str_c)
    for i in range (random.randint(4, 6)):
        c = random.uniform(42, 143)
        wert = f"{c:.1f}".replace(".",",")
        zufallswerte.append(wert + " kHz")
    for i in range(random.randint(4, 9)):
        c = random.uniform(5, 95)
        wert = f"{c:.1f}".replace(".",",")
        zufallswerte.append(wert + " Hz")
    zufallswerte.append("70 Hz")
    zufallswerte.append("20 Hz")
    random.shuffle(zufallswerte)

    data = zufallswerte

    story_messages = [
        f"""
        <div class="story-part">
            <p class="story-intro">
                Die Zeitmaschine zeigt das Jahr 1899. Anscheinend seid ihr ,
               in der Werkstatt eures Urgroßvaters, damals noch ein junger Erfinder, gelandet. 
               Auf einer Bank liegt sein aufgeschlagenes Messheft. Es handelt sich offenbar um,
               Frequenzmessungen an der Zeitspule.
               <img src="static/room2/room2a.png" id="story-img">
            </p>
        </div>
        <div class="story-part">
            <p class="code">
                 · 
                {"<br>  · " .join(map(str,data))}
        
            </p>
        </div>
        """
        
        ]

    task_messages = [            
        "Am Rand der letzten Seite steht eine Notiz:",
        "<b>'Die Spule läuft nur ruhig, wenn der Messwert größer als 20 und kleiner als 70 ist.",
        "Alles andere sind Störungen. Den Durchschnitt der ruhigen Werte in die Spule eingeben.'</b>", 
        "Ihr stellt fest, dass in das Eingabefeld keine Nachkommastellen eingegeben werden können.",
        "Es muss sich also um einen abgerundeten Messwert handeln."
        ]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe02.png" id="status-img">
        """
    ]

    status_diary = [
        """
        Verwischte Seiten eines Tagebuches, nichts zu lesen.
        """
    ]
    hints = [
        "Eine Zahl mit Einheit ist für den Rechner erstmal nur Text.",
        "20 und 70 selbst sind keine ruhigen Werte.",
        "Ganzzahlig teilen: // statt /"
    ]

    return {"task_messages": task_messages, "hints": hints, "solution_function": mittel_messwert, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary }


### SOLUTIONS ###
#Level2 Solution
def mittel_messwert(data):
    summe = 0
    anzahl = 0
    for wert in data:
        teile = wert.split()
        # Nur Angaben mit der Einheit Hz berücksichtigen
        if len(teile) != 2 or teile[1] != "Hz":
            continue
        try:
            messwert = int(teile[0])
        except ValueError:
            # Überspringt z. B. "42,5 Hz" oder "42.5 Hz"
            continue
        if 20 < messwert < 70:
            summe += messwert
            anzahl += 1
    if anzahl == 0:
        return None
    mittelwert = summe // anzahl
    return mittelwert
          