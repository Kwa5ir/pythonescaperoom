import random

def create_level4():
    author = "Sebastian"
    with open("static/diary.txt", "r", encoding="utf-8") as file:
        status_diary = file.readlines()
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

    zeilen = []
    kopf  = "     1 2 3   4 5 6   7 8 9"
    trenn = "   +-------+-------+-------+"
    zeilen.append(kopf)
    zeilen.append(trenn)
    for z in range(9):
        row = data[z]
        zeile_als_text = ""
        for s in range(9):
            if s % 3 == 0:
                zeile_als_text += "| "
            zeile_als_text += str(row[s]) + " "
        zeilen.append(f" {z+1} " + zeile_als_text + "|")
        if z % 3 == 2:
            zeilen.append(trenn)
        
     
    gitter_html = '<p class="story-intro" style="font-size: 18px;">'+"\n".join(zeilen) + "</p>"

    story_messages = [
        f"""
         <div class="story-part">
            <p class="story-intro">
            Wieder bist du einen Sprung in der Zeit vorangeschritten. Mittlerweile macht dir das mulmige Gefühl, was es dir
            beschert, nichts mehr aus. Du siehst dich um, neben einem Kalender, der dir verrät, dass du nun im Jahr 1930 angelangt bist, steht eine riesige Wanduhr. 
           </p>
           <img src="static/room4/room4a.png" id="story-img">
           <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
            </p>
        </div>
        
        <div class="story-part" style="display: none;">
            <p class="story-intro">
                An ihrer Vorderseite sind in einem Quadrat neun Zahnräder mit jeweils neun Ziffern darauf zu sehen und es erinnert dich an etwas....
                an eine Art 'Sudoku'. Hinter den Zahnrädern kannst du ein Geheimfach entdecken. 
                Darin liegt eine Spule, welche du für die Zeitmaschine benötigst
            </p>
            <img src="static/room4/sudoku.jpeg" id="story-img">
            <p>
        {gitter_html}
        </p>
        </div>
        <br>
        """
    ]

    task_messages = ["Die Zeilen und Spalten der Zahnräder scheinen einen Fehler zu haben. Finde den Fehler und gib die",
                     "Position als Liste (zuerst Zeile dann Spalte beginnend bei 1) zurück um das Geheimfach zu öffnen",
                     "und an die Spule zu gelangen."]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe04.png" id="status-img">
        """
    ]

    diary = [
        '24. November - Der Wackelkontakt ist behoben. Beim nächsten Versuch reagierte die Spule sofort. Aber irgendwas stimmt nicht, war jemand in meinen Labor? Vier Teile meiner Versuchsanordnung sind an der falschen Position</br>'
        
    ]
    hints = ["Jeder Wert darf pro Zeile und Spalte nur einmal vorkommen.",
             "Das gesuchte Feld ist dasjenige, das gleichzeitig in Zeile und Spalte doppelt vorkommt.",
             "Mit row.count(wert) kannst du zwar die Zeilen einfach durchlaufen, für die Spalte musst du zuerst aus den einzelnen Zeilen sammeln."]
    
    return {"task_messages": task_messages, "hints": hints, "solution_function": finde_defekt, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary, "diary": diary }

### SOLUTIONS ###

#Level4
def finde_defekt(data):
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
                