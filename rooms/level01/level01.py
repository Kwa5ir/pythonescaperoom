import random
import string
from EscapeRoom import EscapeRoom

def create_level1():
    
    author = "Guybrush Threepwood"
    print("Level 1 created")
    
    secret = "hallo"
    task_messages = [
        """
        Some The
        <img src="static/lochkarten_raetsel.png" id="story-img">
        """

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
        'Path static/lochkarten_raetsel.png'
        '<img src="static/lochkarten_notizzettel.png" id="hint-img">',
        'Lies jede Spalte von oben nach unten.',
        'Loch = 1, kein Loch = 0.',
        
        
    ]
    return {"task_messages": task_messages, "hints": hints, "solution_function": double_solution, "data": secret, "story_messages": story_messages, "author": author, "status_timecore":status_timecore, "status_diary": status_diary } 


### SOLUTIONS ###

def double_solution(secret):
    return secret+secret
