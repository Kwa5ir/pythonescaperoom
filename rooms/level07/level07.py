import pathlib

ZAHLWOERTER = {"zwei":"2", "drei":"3", "vier":"4", "fünf":"5", "sechs":"6", "sieben":"7", "acht":"8", "neun":"9"}

def create_level7():
    author = "Team HH04"
    pfad = pathlib.Path(__file__).parent / "tagebuch.txt"
    with open(pfad, encoding="utf-8") as datei:
        data = datei.read()

    tagebuch_html = "<pre>" + data + "</pre>"

    story_messages = [
    "Du hast es geschafft, du bist wieder zurück im Keller deines Urgroßvaters. Der Zeitkern ist wieder vollständig hergestellt.",
    "Doch irgendetwas hat sich verändert. Du schaust dich um und stellst fest, dass das Zahlenschloss, das zuvor auf",
    "einen der Tische gelegen hat, nun die Kellertür versperrt.",
    "_________________________________________________________________________________________________",
    tagebuch_html,
    "_________________________________________________________________________________________________",
    ]
    
    task_messages= [
    "Schaue dir das Tagebuch deines Urgroßvaters an, vieleicht kannst du diesem entnehmen, wie sich das Schloss",
    "öffnen lässt.",
    ]
    hints = [
    "...",
    "..."
    ]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe07.png" id="status-img">
        """
    ]

    status_diary = [
        """
        Verwischte Seiten eines Tagebuches, nichts zu lesen.
        """
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": found_code, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary }

  

### SOLUTIONS ###

#Level7
def found_code(data):
    code = ""
    for word in data.lower().split():
        if word in ZAHLWOERTER:
            code += ZAHLWOERTER[word]
    return code

