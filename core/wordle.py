from enum import Enum


class Wordle(Enum):
    SIZE = 5
    GRAY = 0
    YELLOW = 1
    GREEN = 2
    TOTAL_WORDS = 14855
    MAX_GUESSES = 6

class WordleState:
    def __init__(self):
        self.guesses = []     # List of guesses of letter class


class Guess:
    def __init__(self, word, state):
        self.word = word
        self.state = state      # list of 0 for grey, 1 for yellow, 2 for green
    
