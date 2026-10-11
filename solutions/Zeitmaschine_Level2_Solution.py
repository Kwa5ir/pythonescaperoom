def run(data):
    summe = 0
    anzahl = 0
    for wert in data:
        messwert = int(wert.split(" ")[0])
        if messwert > 20 and messwert < 70:
            summe += messwert
            anzahl += 1
    mittelwert = summe // anzahl
    return mittelwert