def create_level7():
    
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
    return {"task_messages": task_messages, "hints": hints, "solution_function": found_words, "data": data, "story_messages": story_messages}

  

### SOLUTIONS ###

#Level7
def found_words(self, data):
    solution_words = []
    for word in data:
        if word[0].isupper() and len(word) > 10:
            solution_words.append(word)
    return solution_words

