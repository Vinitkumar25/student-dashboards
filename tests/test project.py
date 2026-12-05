
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from src.analysis import calculate_grade


class StudentProjectTests(unittest.TestCase):

    def test_grade_A_plus(self):
        row = {
            "exam_status": "PRESENT",
            "marks_percentage": 95
        }
        self.assertEqual(calculate_grade(row), "A+")

    def test_grade_A(self):
        row = {
            "exam_status": "PRESENT",
            "marks_percentage": 85
        }
        self.assertEqual(calculate_grade(row), "A")

    def test_grade_B(self):
        row = {
            "exam_status": "PRESENT",
            "marks_percentage": 75
        }
        self.assertEqual(calculate_grade(row), "B")

    def test_absent(self):
        row = {
            "exam_status": "ABSENT",
            "marks_percentage": 0
        }
        self.assertEqual(calculate_grade(row), "AB")


if __name__ == "__main__":
    unittest.main()