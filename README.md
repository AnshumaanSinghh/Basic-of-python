# Basics of Python

Short Python programs I wrote while learning the language: input, conditions, loops and pattern printing. Each file runs on its own.

| File | What it does |
| --- | --- |
| [`ifelse.py`](ifelse.py) | Profit or loss from cost price and selling price |
| [`multipleconditions.py`](multipleconditions.py) | Grades two subjects with `and` / `or` conditions |
| [`nestedifelse.py`](nestedifelse.py) | Divisibility by 3, 5 and 15 with nested `if` |
| [`matchcasex.py`](matchcasex.py) | A four-operation calculator using `match` / `case` |
| [`forloops.py`](forloops.py) | Iterating over a list with `for` |
| [`whileloop.py`](whileloop.py) | Counting with a `while` loop |
| [`fibonacci.py`](fibonacci.py) | Prints the first n Fibonacci numbers |
| [`palindrome.py`](palindrome.py) | Checks whether a number is a palindrome |
| [`primeno.py`](primeno.py) | Factorial of n with `math.factorial` (the file name says prime, but it is a factorial program) |
| [`patternprinting.py`](patternprinting.py) | Prints a square number pattern |
| [`questions.py`](questions.py) | Prints a number pyramid |

## Run

You need Python 3.10 or newer, because `matchcasex.py` uses `match` / `case`.

```sh
python fibonacci.py
```

Most files ask for input when they start. `forloops.py` and `whileloop.py` do not.

## Check

```sh
python test_programs.py
```

This runs every program with sample input and checks the output. GitHub Actions runs the same command on every push.

## Related repo

[Python-codes](https://github.com/AnshumaanSinghh/Python-codes) holds the same eleven programs from the same first commit. This repo is the main copy.

## License

[MIT](LICENSE)
