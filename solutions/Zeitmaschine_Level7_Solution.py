ZAHLWOERTER = {"zwei":"2", "drei":"3", "vier":"4", "fünf":"5", "sechs":"6", "sieben":"7", "acht":"8", "neun":"9"}

def run(data):
    code = ""
    for word in data.lower().split():
        if word in ZAHLWOERTER:
            code += ZAHLWOERTER[word]
    return code
    