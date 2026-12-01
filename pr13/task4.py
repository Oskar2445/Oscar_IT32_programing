"""Завдання 4. Тренажер усного рахунку."""
import math
import random
import sys
from datetime import datetime
from pathlib import Path

from student import YEAR, print_header

HISTORY = Path(__file__).resolve().parent / "results" / "history.csv"
HEADER = "# datetime;score;seconds"


def make_questions():
    """Повертає 5 пар (приклад, правильна відповідь)."""
    root = random.randint(4, 30)
    number = random.randint(3, 6)
    common = random.randint(2, 12)
    a, b = common * random.randint(2, 7), common * random.randint(2, 7)
    n, k = random.randint(5, 9), random.randint(2, 3)
    percent, base = random.choice([5, 10, 20, 25, 50]), 20 * random.randint(2, 20)
    return [
        (f"sqrt({root * root})", math.isqrt(root * root)),
        (f"{number}!", math.factorial(number)),
        (f"gcd({a}, {b})", math.gcd(a, b)),
        (f"comb({n}, {k})", math.comb(n, k)),
        (f"{percent}% of {base}", percent * base // 100),
    ]


def ask(number, text):
    try:
        return int(input(f"{number}) {text} = "))
    except (ValueError, EOFError):
        return None     # нечислова або порожня відповідь вважається неправильною


def save_attempt(moment, score, seconds):
    HISTORY.parent.mkdir(exist_ok=True)
    is_new = not HISTORY.exists()
    with HISTORY.open("a", encoding="utf-8") as file:
        if is_new:
            file.write(HEADER + "\n")
        file.write(f"{moment:%Y-%m-%d %H:%M};{score};{seconds:.1f}\n")


def load_history():
    attempts = []
    for line in HISTORY.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        try:
            moment, score, seconds = line.split(";")
            attempts.append((datetime.strptime(moment, "%Y-%m-%d %H:%M"),
                             int(score), float(seconds)))
        except ValueError:
            print(f"warning: bad history line skipped: {line}", file=sys.stderr)
    return attempts


def main():
    print_header()
    random.seed(YEAR)   # однакові приклади при кожному запуску
    questions = make_questions()
    score = 0
    start = datetime.now()
    try:
        for number, (text, answer) in enumerate(questions, 1):
            if ask(number, text) == answer:
                score += 1
                print("   correct")
            else:
                print(f"   wrong, answer: {answer}")
    except KeyboardInterrupt:
        print("\ninterrupted, attempt not saved", file=sys.stderr)
        sys.exit(1)
    seconds = (datetime.now() - start).total_seconds()
    print(f"score: {score}/{len(questions)}, time: {seconds:.1f} s")

    try:
        save_attempt(start, score, seconds)
        attempts = load_history()
    except OSError as error:
        print(f"error: history: {error}", file=sys.stderr)
        sys.exit(1)
    # найкраща: більше балів, а за рівних балів - менше часу
    moment, best, time = max(attempts, key=lambda item: (item[1], -item[2]))
    print(f"attempts: {len(attempts)}, best: {best}/{len(questions)} in {time:.1f} s "
          f"({moment:%Y-%m-%d %H:%M})")


if __name__ == "__main__":
    main()
