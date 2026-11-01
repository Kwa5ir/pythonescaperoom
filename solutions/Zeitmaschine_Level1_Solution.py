def entschluesseln(wort):
    ergebnis = ""
    for z in wort:
        position = ZEICHEN.index(z)
        neue_position = (position - VERSCHIEBUNG) % len(ZEICHEN)
        ergebnis += ZEICHEN[neue_position]
    return ergebnis
 
def prolog_solution(anzeigen):
    echte = []
    for anzeige in anzeigen:
        if anzeige.startswith("1924"):
            echte.append(anzeige)
 
    echte.sort()
 
    woerter = []
    for anzeige in echte:
        geheim = anzeige.split(" | ")[1]
        woerter.append(entschluesseln(geheim))
 
    return woerter[-1]

def run(data):