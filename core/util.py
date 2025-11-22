def getWordleAnswers():
    words = []
    with open("wordle_answers.txt", "r") as f:
        for line in f:
            line = line.strip("\n")
            words.append(line)

    return words

def getWordleWords():
    words = []
    with open("wordle_words.txt", "r") as f:
        for line in f:
            line = line.strip("\n")
            words.append(line)

    return words

def getAllWordleWords():
    return getWordleWords() + getWordleAnswers()

