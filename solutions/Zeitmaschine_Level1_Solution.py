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