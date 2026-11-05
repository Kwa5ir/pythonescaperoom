import random
import datetime

def create_level3():
    author = "Sebastian"
    with open("static/diary.txt", "r", encoding="utf-8") as file:
        status_diary = file.readlines()
    possible_solutions = ["ZEITKERN", "ZEITACHSE", "ZEITREISE", "ZEITVERSCHIEBUNG", "ZEITMASCHINE"]
    solution_word = random.choice(possible_solutions)
    secret_days = sorted(random.sample(range(31,152), len(solution_word)))
    data = []
    for day, letter in zip(secret_days, solution_word):
        date = datetime.date(1912, 1, 1) + datetime.timedelta(days=day)
        date_text = date.strftime("%d.%m.%Y")
        log = f"[{date_text}] SECRET: {letter}"
        data.append(log)

    wrong_logs = [
    "[03.03.1912] INFO: Zeitspule kalibriert",
    "[09.03.1912] ERROR: SECRET-Modul nicht gefunden",
    "[19.02.1912] ERROR: Spannung zu niedrig",
    "[04.03.1912] DEBUG: Resonanz bei 44 Hz",
    "[01.03.1912] INFO: DeLorean noch nicht verfügbar",
    "[07.03.1912] WARN: Gehäuse überhitzt",
    "[15.05.1912] DEBUG: Protokoll gesichert",
    "[12.02.1912] INFO: Messreihe abgeschlossen",
    "[03.03.1912] DEBUG: secret: x",
    ]

    data += wrong_logs

    random.shuffle(data)
    
    story_messages = [
        f"""
        <div class="story-part">
            <p class="story-intro">
                Wieder ein heller Lichtblitz, ein anderer Ort eine Andere Zeit.

                Der Kalender an der Wand zeigt 1912. Du befindest dich in einem verlassenen Bahnhof, den jemand hastig in ein provisorisches Labor verwandelt hat. Staub liegt auf den Bänken, Kabel winden sich über den Boden, und zwischen alten Fahrplänen stehen seltsame Messgeräte.

            </p>
            <img src="static/room3/room3a.png" id="story-img">
        
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
            </p>
        </div>
        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Da erwacht die Zeitmaschine plötzlich zum Leben. Es flackert, ein leises Klicken ertönt – und mehrere Papierstreifen kommen aus den Gerät....
                Was hat das nur zu bedeuten,
            </p>
            <img src="static/room3/log.png" id="story-img">
            <p class="story-intro">
_________________________________________________________________________________________________<br>
{"<br>".join(map(str,data))}
<br>_________________________________________________________________________________________________
</p>
                          
            <p class="button-center">
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
          </div>
        """
    ]
    
    task_messages = [
        "Du musst die notwendigen Log-Einträge filtern um an das Lösungswort zu kommen."
    ]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe03.png" id="status-img">
        """
    ]

    diary = [
        '19. August - Ein kleiner Fortschritt: Zwei Minuten lang blieb das Feld stabil. Ich notierte sieben Messwerte, bevor die Apparatur plötzlich verstummte. Die Ursache ist vermutlich ein Wackelkontakt.</br>'
    ]
    hints = [
        "Nicht jede Zeile erzählt die Wahrheit.",
        "Achte auf das Datum der Einträge."
    ]


    return {"task_messages": task_messages, "hints": hints, "solution_function": found_SECRET, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary , "diary": diary}



### SOLUTIONS ###
#Level3
def found_SECRET(data):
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