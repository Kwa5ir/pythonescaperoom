ZEICHEN = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def run(geheimtext):
    zaehler = {}
    for z in geheimtext:
        if z != " ":
            if z in zaehler:
                zaehler[z] += 1
            else:
                zaehler[z] = 1

    haeufigstes = ""
    for z in zaehler:
        if haeufigstes == "" or zaehler[z] > zaehler[haeufigstes]:
            haeufigstes = z
 
    verschiebung = (ZEICHEN.index(haeufigstes) - ZEICHEN.index("E")) % len(ZEICHEN)
 
    klartext = verschluesseln(geheimtext, -verschiebung)

    return klartext.split(" ")[-1]


def verschluesseln(text, verschiebung):
    ergebnis = ""
    for z in text:
        if z == " ":
            ergebnis += " "                    # Leerzeichen bleiben stehen
        else:
            position = ZEICHEN.index(z)
            neue_position = (position + verschiebung) % len(ZEICHEN)
            ergebnis += ZEICHEN[neue_position]
    return ergebnis