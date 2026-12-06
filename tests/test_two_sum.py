
import subprocess
import sys
import unittest
from pathlib import Path


class TestTwoSum(unittest.TestCase):

    def run_program(self, input_data):
        file_path = (
            Path(__file__).parent.parent
            / "01-arrays"
            / "two-sum-optimized.py"
        )

        result = subprocess.run(
            [sys.executable, str(file_path)],
            input=input_data,
            text=True,
            capture_output=True
        )

        return result.stdout.strip()

    def test_normal_case(self):
        self.assertEqual(
            self.run_program("4\n2 7 11 15\n9\n"),
            "0 1"
        )

    def test_duplicate_numbers(self):
        self.assertEqual(
            self.run_program("2\n3 3\n6\n"),
            "0 1"
        )

    def test_no_solution(self):
        self.assertEqual(
            self.run_program("3\n1 2 3\n10\n"),
            ""
        )


if __name__ == "__main__":
    unittest.main()
