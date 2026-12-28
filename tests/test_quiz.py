"""Tests. Run: python3 -m unittest discover -s tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from quiz import load_questions, score  # noqa: E402


class QuizTest(unittest.TestCase):
    def test_load_all(self):
        questions = load_questions()
        self.assertGreaterEqual(len(questions), 15)
        for q in questions:
            self.assertTrue(q["question"])
            self.assertTrue(q["points"])
            self.assertTrue(q["keywords"])

    def test_filter_period(self):
        questions = load_questions("德国古典")
        self.assertTrue(questions)
        self.assertTrue(all(q["period"] == "德国古典" for q in questions))

    def test_score(self):
        self.assertEqual(score("苏格拉底提问反驳", ["苏格拉底", "提问", "反驳"]), 1.0)
        self.assertEqual(score("", ["苏格拉底"]), 0.0)
        self.assertAlmostEqual(score("苏格拉底", ["苏格拉底", "提问"]), 0.5)


if __name__ == "__main__":
    unittest.main()
