def run(data):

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