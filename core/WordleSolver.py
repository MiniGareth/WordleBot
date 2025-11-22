from wordle import Guess, Wordle
from util import getAllWordleWords


class WordleSolver:
    def __init__(self):
        self.words = getAllWordleWords()
        self.guesses = []

    def guess(self):
        return self.words[0]
    
    def update(self, guess: Guess):
        assert len(self.guesses) < Wordle.MAX_GUESSES.value
        greenIndexLetters = []
        yellowIndexLetters = []
        grayIndexLetters = []
        for i in range(Wordle.SIZE.value):
            if guess.state[i] == Wordle.GREEN.value:
                greenIndexLetters.append((guess.word[i], i))
            elif guess.state[i] == Wordle.YELLOW.value:
                yellowIndexLetters.append((guess.word[i], i))
            else:
                grayIndexLetters.append((guess.word[i], i))

        # print(greenIndexLetters, yellowIndexLetters, grayIndexLetters)
        newWords = []
        for word in self.words:
            # Check if word contains gray letters
            passGrayCheck = True
            for c, i in grayIndexLetters:
                if c in word:
                    passGrayCheck = False
                    break

            # Check if word contains yellow letters not in position
            containsLetter = True
            correctPosition = True
            for c, i in yellowIndexLetters:
                if c not in word:
                    containsLetter = False
                    break
                elif c == word[i]:
                    correctPosition = False
                    break

            passYellowCheck = containsLetter and correctPosition

            # Check if it contains green letters in position
            passGreenCheck = True
            for c, i in greenIndexLetters:
                if word[i] != c:
                    passGreenCheck = False
                    break

            if passYellowCheck and passGreenCheck and passGrayCheck:
                newWords.append(word)

            # if word == "teach":
            #     print(passGreenCheck, passYellowCheck, passGrayCheck)
            #     print("h" in "teach")
            #     print("r" in "teach")

        self.guesses.append(guess)
        self.words = newWords

        # TEACH, BEACH, THERE, STARE, WHERE

                
                    



    
