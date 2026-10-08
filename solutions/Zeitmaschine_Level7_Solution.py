def run(data):
    solution_words = []
    for word in data:
        if word[0].isupper() and len(word) > 10:
            solution_words.append(word)
    return solution_words
    