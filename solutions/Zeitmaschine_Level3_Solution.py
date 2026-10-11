def run(data):
    buchstaben = {}
    for log in data:
        log_new = log.split("] ")
        if log_new[1].startswith("SECRET:"):
            log_datum = log.split("[")[1].split("]")[0]
            datum_teile = log_datum.split(".")
            tag = int(datum_teile[0])
            monat = int(datum_teile[1])
            key = tag + monat * 100
            buchstaben[key] = log[-1]
    ergebnis = ""
    for monat in range(1, 13):
        for tag in range(1,32):
            key = tag + monat * 100
            if key in buchstaben:
                ergebnis += buchstaben[key]
    return ergebnis
    