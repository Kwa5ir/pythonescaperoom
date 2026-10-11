def run(data):
        needed_logs = []
        for log in data:
            log_new = log.split("] ")
            if log_new[1].startswith("SECRET:"):
                needed_logs.append(log)
        sorted_logs = sorted(needed_logs)
        ergebnis = ""
        for log in sorted_logs:
            ergebnis += log[-1]

        return ergebnis
    