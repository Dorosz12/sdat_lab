import unittest
from unittest.mock import Mock

from quiz import QUESTIONS, calculate_score, is_correct_answer, play_quiz


class TestQuiz(unittest.TestCase):

    def test_correct_answer_ignores_case_and_surrounding_spaces(self):
        test_cases = [
            ("A", "A"),
            ("a", "A"),
            (" a ", "A"),
            (" B ", "B"),
            ("c", "C"),
        ]

        for answer, correct_answer in test_cases:
            with self.subTest(answer=answer):
                self.assertTrue(
                    is_correct_answer(answer, correct_answer)
                )

    def test_empty_or_invalid_answer_is_incorrect(self):
        for answer in ["", " ", "X"]:
            with self.subTest(answer=answer):
                self.assertFalse(
                    is_correct_answer(answer, "B")
                )

    def test_calculate_score_returns_correct_and_total_counts(self):
        self.assertEqual(
            calculate_score([True, False, True, False, True]),
            (3, 5)
        )

    def test_calculate_score_handles_no_questions(self):
        self.assertEqual(
            calculate_score([]),
            (0, 0)
        )

    def test_play_quiz_shows_choices_gives_feedback_and_asks_once_per_question(self):
        answers = Mock(side_effect=[" b ", "X", "", "A", " b "])
        output = []

        result = play_quiz(
            input_fn=answers,
            output_fn=output.append
        )

        self.assertEqual(result, (3, 5))
        self.assertEqual(answers.call_count, len(QUESTIONS))

        displayed = "\n".join(output)

        self.assertIn("A) func", displayed)
        self.assertIn("B) def", displayed)
        self.assertIn("Correct!", displayed)
        self.assertIn(
            "Not quite. The correct answer is C) dictionary.",
            displayed
        )
        self.assertIn("You scored 3 out of 5.", displayed)


if __name__ == "__main__":
    unittest.main()