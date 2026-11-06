ZAHLWOERTER = {"zwei":"2", "drei":"3", "vier":"4", "fünf":"5", "sechs":"6", "sieben":"7", "acht":"8", "neun":"9"}

def create_level7():
    author = "Team HH04"
    with open("static/diary.txt", "r", encoding="utf-8") as file:
        status_diary = file.readlines()
    data = "".join(status_diary)

    tagebuch_html = '<p class="story-intro" style="font-size: 18px;">' + data + '</p>'

    story_messages = [
        f"""
        <div class="story-part">
            <p class="story-intro">
                Du hast es geschafft,du bist wieder im Keller deines Urgroßvaters.
                Der Zeitkern ist wieder vollständig hergestellt.
            </p>
            <img src="static/room7/room7a.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>
            </p>
        </div>

        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Dir fällt die Box mit den Zahlenschloss ins Augem, gab es da nicht Auffälligkeiten im den Tagebucheinträgen?

    <img src="static/room0/room0a.png" id="story-img">
                
                Du schlägst das Tagebuch deines Urgroßvaters auf:
            </p>
            {tagebuch_html}
            <p class="button-center">
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
        </div>
        """
    ]
    
    task_messages= [
    "Schaue dir das Tagebuch deines Urgroßvaters an, darin steht zu jeder Zeitstufe ein Hinweis auf eine Ziffer des Zahlenschlosses.",
    "Schreibe eine Funktion wie zuvor <code>run(data)</code>. In <code>data</code> erhältst du den Text des Tagebuchs als String.",
    "Gib den sechsstelligen Code als String zurück, die Ziffern in der Reihenfolge der Zeitstufen."
    ]
    hints = [
    "Die Ziffern stehen nicht als Zahl im Text, sondern ausgeschrieben.",
    "Zerlege den Text mit <code>split()</code> in einzelne Wörter und prüfe jedes Wort.",
    "Ein Dictionary wie <code>{\"vier\": \"4\",...}</code> hilft dir, ein Zahlwort in eine Ziffer zu übersetzen."
    ]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe07.png" id="status-img">
        """
    ]

    diary = []

    return {"task_messages": task_messages, "hints": hints, "solution_function": found_code, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary, "diary": diary}

  

### SOLUTIONS ###

#Level7
def found_code(data):
    code = ""
    for word in data.lower().split():
        if word in ZAHLWOERTER:
            code += ZAHLWOERTER[word]
    return code


