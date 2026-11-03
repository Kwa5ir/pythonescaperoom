NUMMERN = [8, 3, 12]  

def rueckwaerts(text):
    return text[::-1]

def run(data):
    ende_bild = data.find(b"IEND") + 8
    versteck = data[ende_bild:].decode("utf-8")
    funksprueche = {}

    for zeile in versteck.split("\n"):
        nr, text = zeile.split(";")
        funksprueche[int(nr)] = rueckwaerts(text)

    nachricht = []
    for nr in NUMMERN:
        nachricht.append(funksprueche[nr])
    return nachricht[-1].split(": ")[1]
