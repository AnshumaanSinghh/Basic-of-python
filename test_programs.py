"""Runs every program with sample input and checks what it prints.

    python test_programs.py
"""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))

# (file, what to type, text that must be the end of the output)
CASES = [
    ("fibonacci.py", "6", "fibonacci sequence:\n0\n1\n1\n2\n3\n5"),
    ("fibonacci.py", "1", "fibonacci series is 1 :\n0"),
    ("fibonacci.py", "0", "please enter positive number"),
    ("forloops.py", "", "apple\nbanana\ngrapes\n1\n10\n20\n3\n45\n60"),
    ("ifelse.py", "10 5", "shopkeeper made the loss"),
    ("ifelse.py", "5 5", "mja nhi aya"),
    ("ifelse.py", "5 10", "moti chain mota paisa"),
    ("matchcasex.py", "6 3 +", "sum of number 9"),
    ("matchcasex.py", "6 3 -", "difference of number is: 3"),
    ("matchcasex.py", "6 3 *", "multiplication of number is: 18"),
    ("matchcasex.py", "6 3 /", "divison of number is: 2.0"),
    ("matchcasex.py", "6 0 /", "cannot divide by zero"),
    ("matchcasex.py", "6 3 x", "enter a valid operator"),
    ("multipleconditions.py", "90 80", "mauj krdi"),
    ("multipleconditions.py", "70 10", "theek hai"),
    ("multipleconditions.py", "10 10", "better luck next time"),
    ("nestedifelse.py", "30", "no is divisible by 15"),
    ("nestedifelse.py", "9", "Number is not divisible by 15 but divisible by 3 or 5"),
    ("nestedifelse.py", "7", "no is neither divisible by 3 or 5"),
    ("palindrome.py", "121", "enter n digit no\n:reverse 121\npallindrome"),
    ("palindrome.py", "123", "enter n digit no\n:reverse 321\nnot palindrome"),
    ("patternprinting.py", "3", "123\n\n123\n\n123"),
    ("primeno.py", "5", "The factorial of n is : 120"),
    ("primeno.py", "-1", "factorial is not defined for negative numbers"),
    ("questions.py", "3", "  1\n 123\n12345"),
    ("whileloop.py", "", "2\n12\n22\n32\n42\n52\n62\n72\n82\n92"),
]


class ProgramTests(unittest.TestCase):
    def test_output(self):
        for name, typed, expected in CASES:
            with self.subTest(file=name, typed=typed):
                result = subprocess.run(
                    [sys.executable, os.path.join(HERE, name)],
                    input=typed.replace(" ", "\n") + "\n",
                    capture_output=True, text=True, timeout=20,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.rstrip().endswith(expected), result.stdout)


if __name__ == "__main__":
    unittest.main()
