import random
def create_level7():
    author = "Guybrush Threepwood"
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
    return {"task_messages": task_messages, "hints": hints, "solution_function": found_words, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary }

  

### SOLUTIONS ###

#Level7
def found_words(data):
    solution_words = []
    for word in data:
        if word[0].isupper() and len(word) > 10:
            solution_words.append(word)
    return solution_words

