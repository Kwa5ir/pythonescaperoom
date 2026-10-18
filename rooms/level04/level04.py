import random

def create_level4():
    author = "Sebastian"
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
        '<img src="/static/room4/room04b.png" id="status-img">',
    ]

    task_messages = ["Platzhalter"]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe04.png" id="status-img">
        """
    ]

    status_diary = [
        """
        Verwischte Seiten eines Tagebuches, nichts zu lesen.
        """
    ]
    hints = ["Platzhalter"]
    
    return {"task_messages": task_messages, "hints": hints, "solution_function": finde_defekt, "data": data, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary }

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
                