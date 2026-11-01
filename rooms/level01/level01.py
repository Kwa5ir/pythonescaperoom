import random
from EscapeRoom import EscapeRoom

ZEICHEN = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
VERSCHIEBUNG = 7

def verschluesseln(wort):
    ergebnis = ""
    for z in wort:
        position = ZEICHEN.index(z)
        neue_position = (position + VERSCHIEBUNG) % len(ZEICHEN)
        ergebnis += ZEICHEN[neue_position]
    return ergebnis

def create_level1():
    author = "Julia"
    woerter = ["DIE", "STARTSEQUENZ", "LAUTET", "1899"]   # 1899 ist Jahr der ersten Zeitstufe 
    anzeigen = []
    for i in range(len(woerter)):
        tag = (i + 1) * 6 + random.randint(0, 4)          # Tage steigen immer an
        anzeigen.append(f"1924-03-{tag:02d} | {verschluesseln(woerter[i])}")
 
    stoerungen = ["ZEITKERN", "FEHLER", "STOPP", "RUECKKEHR", "1931"]
    for i in range(random.randint(3, 5)):
        jahr = random.randint(1925, 1999)
        tag = random.randint(1, 28)
        anzeigen.append(f"{jahr}-03-{tag:02d} | {verschluesseln(random.choice(stoerungen))}")
 
    random.shuffle(anzeigen)
    data = anzeigen

    task_messages = [
        """
        <p>Auf dem Schreibtisch liegt ein Brief.</p>
        <p><i>
            Wenn du diese Zeilen liest, ist der Zeitkern vermutlich bereits aktiv.<br>
            Ich habe die Maschine nie fertiggestellt. Jeder Sprung benötigt eine Berechnung,
            die nur jemand ausführen kann, der meine Nachricht versteht.<br>
            Folge den Zeitmarken. Vertraue nicht jeder Anzeige.<br>
            ~Friedrich Wilhelm Bergmann, 1924
        </i></p>
        <p>Beim Einschalten erscheint auf dem Bildschirm:</p>
        <pre>
ZEITKERN AKTIV
AKTUELLE ZEITKOORDINATE: UNBEKANNT
SYSTEMSTATUS: BESCHÄDIGT
NOTFALLPROTOKOLL: 7 SPRÜNGE ERFORDERLICH
        </pre>
        """,
        """
        <p>Darunter flackert eine Liste verschlüsselter Anzeigen, jede mit einer Zeitmarke,
        zum Beispiel <code>1924-03-07 | KPL</code>.</p>
        <p>Schreibe eine Funktion, die die Liste auswertet und die <b>Jahreszahl der Startsequenz</b> zurückgibt.</p>
        """
    ]



    ]
    story_messages = [ 
        """
        <div class="story-part">
            <p class="story-intro">
                Als das Licht erlischt, finde ich mich in einer völlig anderen Umgebung wieder. Der Keller ist verschwunden. 
                Stattdessen stehe ich in einer alten Werkstatt. Überall liegen Pläne, Werkzeuge und Bauteile herum. 
                Durch die Fenster fällt das Licht eines sonnigen Tages, und auf einem Kalender entdecke ich das Datum: 1924.

            </p>
            <img src="static/room1/room1a.png" id="story-img">
        
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
            </p>
        </div>

        <div class="story-part" style="display: none;">
            <p class="story-intro">
                Ich bin in der Vergangenheit gelandet – in der Werkstatt meines Urgroßvaters.
                Noch bevor ich die Situation begreifen kann, erkenne ich die Maschine wieder. 
                Es handelt sich um eine frühere Version der Zeitmaschine aus dem Keller. 
                Durch unseren Zeitsprung wurde sie jedoch schwer beschädigt. 
                Mehrere Leitungen sind durchgebrannt, der Zeitkern flackert unregelmäßig und einige wichtige Bauteile fehlen vollständig.

            </p>
            <img src="static/room1/room1b.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-next btn btn-primary">Weiter</button>    
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
        </div>
                <div class="story-part" style="display: none;">
            <p class="story-intro">
                Auf einem Schreibtisch finde ich eine Notiz meines Urgroßvaters. 
                Darin erklärt er, dass der Zeitkern nur über eine begrenzte Energiereserve verfügt. 
                Ein direkter Sprung zurück in die Gegenwart ist deshalb unmöglich. 
                Die Maschine kann nur schrittweise durch die Zeit reisen. 
                Jeder weitere Sprung benötigt Energie und muss durch ein spezielles Notfallprogramm freigeschaltet werden.

                Mein Urgroßvater hat für genau diesen Fall ein Sicherheitssystem eingebaut. 
                Jeder Zeitsprung ist an eine historische Prüfaufgabe gebunden. 
                Um die Maschine zu aktivieren, müssen wir Fragen und Rätsel lösen, die sich auf den jeweiligen Zeitabschnitt beziehen. 
                Die Antworten dürfen jedoch nicht einfach eingegeben werden. Sie müssen mithilfe kleiner Programme berechnet werden.

                Jeder Zeitabschnitt bringt mich der Gegenwart ein Stück näher. Gleichzeitig erfahre ich immer mehr über meinen Urgroßvater. 
                In jeder Werkstatt, jedem Brief und jeder hinterlassenen Notiz finden wir neue Hinweise auf sein Leben und seine Forschungen. 
                Zunächst glaube ich, dass er die Zeitmaschine lediglich aus wissenschaftlicher Neugier entwickelt hat. 
                Doch je mehr wir über seine Vergangenheit herausfinden, desto deutlicher wird, dass hinter seiner Arbeit ein persönlicher Grund steckt.
                Mein Urgroßvater wollte nicht nur die Zeit erforschen. Er wollte ein Ereignis verhindern, das unsere gesamte Familie beinahe zerstört hätte

            </p>
            <img src="static/room1/room1c.png" id="story-img">
            <p class="button-center">
                <button type="button" class="story-back btn btn-secondary">Zurück</button>
            </p>
        </div>
        """
    ]
    status_timecore = [
        """
        <img src="/static/timecore/timecoe01.png" id="status-img">
        """
    ]

    status_diary = [
        """
        Verwischte Seiten eines Tagebuches, nichts zu lesen.
        """
    ]

    hints = [
        'Bergmann schrieb 1924. Anzeigen aus späteren Jahren können nicht von ihm stammen.',
        'Folge den Zeitmarken, bringe die echten Anzeigen in die richtige Reihenfolge.',
        'Jedes Zeichen wurde um so viele Stellen verschoben, wie das Notfallprotokoll Sprünge nennt. '
        'Nach Z geht das Alphabet mit 0 bis 9 weiter.',     
        
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": double_solution, "data": secret, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary } 


### SOLUTIONS ###

def entschluesseln(wort):
    ergebnis = ""
    for z in wort:
        position = ZEICHEN.index(z)
        neue_position = (position - VERSCHIEBUNG) % len(ZEICHEN)
        ergebnis += ZEICHEN[neue_position]
    return ergebnis
 
def zeitsprung_solution(anzeigen):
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