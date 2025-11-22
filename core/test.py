import unittest

from WordleSolver import WordleSolver
from wordle import Guess, Wordle

class WordleSolverTest(unittest.TestCase):

    def test_yellow_check(self):
        answer = "teach"
        guess = Guess("strae", [Wordle.GRAY.value, 
                                Wordle.YELLOW.value,
                                Wordle.GRAY.value, 
                                Wordle.YELLOW.value,
                                Wordle.YELLOW.value])
        solver = WordleSolver()
        self.assertEqual(len(solver.words), Wordle.TOTAL_WORDS.value)
        solver.update(guess)
        self.assertLess(len(solver.words), Wordle.TOTAL_WORDS.value)
        self.assertIn(answer, solver.words)
    
    def test_green_check(self):
        answer = "teach"
        guess = Guess("beach", [Wordle.GRAY.value, 
                                Wordle.GREEN.value,
                                Wordle.GREEN.value, 
                                Wordle.GREEN.value,
                                Wordle.GREEN.value])
        solver = WordleSolver()
        self.assertEqual(len(solver.words), Wordle.TOTAL_WORDS.value)
        solver.update(guess)
        self.assertLess(len(solver.words), Wordle.TOTAL_WORDS.value)
        self.assertIn(answer, solver.words)
        # print(solver.words)

    def test_yellow_and_green_check(self):
        answer = "teach"
        guess_word ="there"
        guess = Guess(guess_word, [Wordle.GREEN.value, 
                                Wordle.YELLOW.value,
                                Wordle.YELLOW.value, 
                                Wordle.GRAY.value,
                                Wordle.YELLOW.value])
        solver = WordleSolver()
        self.assertEqual(len(solver.words), Wordle.TOTAL_WORDS.value)
        solver.update(guess)
        self.assertLess(len(solver.words), Wordle.TOTAL_WORDS.value)
        self.assertIn(answer, solver.words)
        self.assertNotIn(guess_word, solver.words)
        # print(solver.words)

    def test_gray_check(self):
        answer = "teach"
        guess_word ="blink"
        guess = Guess(guess_word, [Wordle.GRAY.value, 
                                Wordle.GRAY.value,
                                Wordle.GRAY.value, 
                                Wordle.GRAY.value,
                                Wordle.GRAY.value])
        solver = WordleSolver()
        self.assertEqual(len(solver.words), Wordle.TOTAL_WORDS.value)
        solver.update(guess)
        self.assertLess(len(solver.words), Wordle.TOTAL_WORDS.value)
        self.assertIn(answer, solver.words)
        self.assertNotIn(guess_word, solver.words)
        for word in solver.words:
            for c in guess_word:
                self.assertNotIn(c, word)
                # print(c, word)
        # print(solver.words)

    def test_full_case_1(self):
        answer = "ankle"
        guesses = [Guess("weary", [0,1,1,0,0]), 
                   Guess("blink", [0,1,0,1,1]), 
                   Guess("nitro", [1,0,0,0,0]), 
                   Guess("lakes", [1,1,2,1,0]),
                   Guess("ankle", [2,2,2,2,2])]

        solver = WordleSolver()
        self.assertEqual(len(solver.words), Wordle.TOTAL_WORDS.value)
        for guess in guesses:
            solver.update(guess)
            self.assertLess(len(solver.words), Wordle.TOTAL_WORDS.value)
            self.assertIn(answer, solver.words)    
            # print(solver.words)

    def test_full_case_2(self):
        # answer = "ankle"
        guesses = [Guess("ghast", [0,1,0,0,1]), 
                   Guess("blind", [0,0,0,0,0]), 
                   Guess("ready", [1,1,0,0,0]), 
                   Guess("there", [1,1,1,1,1]),
                   Guess("earth", [2,0,1,1,1]),
                   Guess("ether", [2,2,2,2,2])]

        solver = WordleSolver()
        self.assertEqual(len(solver.words), Wordle.TOTAL_WORDS.value)
        for guess in guesses:
            solver.update(guess)
            self.assertLess(len(solver.words), Wordle.TOTAL_WORDS.value)
            # self.assertIn(answer, solver.words)    
            print(solver.words)    

if __name__ == "__main__":
    unittest.main()