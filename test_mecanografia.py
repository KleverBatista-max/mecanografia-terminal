import unittest

from mecanografia import Practice


class PracticeTests(unittest.TestCase):
    def test_correct_characters_include_accents_and_spaces(self):
        practice = Practice("té río")
        for character in "té río":
            practice.type_character(character)
        self.assertTrue(practice.finished)
        self.assertEqual(practice.score(12), (6.0, 100.0))

    def test_wrong_character_does_not_count_toward_speed(self):
        practice = Practice("té")
        for character in "te":
            practice.type_character(character)
        self.assertTrue(practice.finished)
        self.assertEqual(practice.score(12), (1.0, 50.0))

    def test_correction_restores_speed_but_keeps_error_in_accuracy(self):
        practice = Practice("sol")
        for character in "sx":
            practice.type_character(character)
        practice.backspace()
        for character in "ol":
            practice.type_character(character)
        self.assertEqual(practice.score(6), (6.0, 75.0))

    def test_removing_correct_character_reduces_speed(self):
        practice = Practice("sol")
        practice.type_character("s")
        practice.backspace()
        self.assertEqual(practice.score(6), (0.0, 100.0))

    def test_empty_input_and_nonpositive_time(self):
        practice = Practice("sol")
        practice.backspace()
        for value in ("", "\n", "\t", "sol"):
            practice.type_character(value)
        self.assertEqual(practice.score(10), (0.0, 0.0))
        practice.type_character("s")
        for seconds in (0, -1):
            self.assertEqual(practice.score(seconds), (0.0, 100.0))

    def test_input_after_finishing_is_ignored(self):
        practice = Practice("a")
        practice.type_character("a")
        practice.type_character("x")
        self.assertEqual(practice.typed, ["a"])
        self.assertEqual(practice.score(12), (1.0, 100.0))


if __name__ == "__main__":
    unittest.main()
