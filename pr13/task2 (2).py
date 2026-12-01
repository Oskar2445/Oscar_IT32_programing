"""Завдання 2. Аналіз витрат за датами."""
import math
import sys
from datetime import date, timedelta
from pathlib import Path

from student import print_header

DATA = Path(__file__).resolve().parent / "data" / "expenses.csv"


def load_expenses(path):
    """Повертає список (date, amount); зіпсовані рядки пропускає з попередженням."""
    records = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            day_text, _, amount_text, _ = line.split(";")
            day = date.fromisoformat(day_text.strip())
            amount = float(amount_text)
            if not math.isfinite(amount) or amount < 0:
                raise ValueError("amount must be a non-negative number")
        except ValueError as error:
            print(f"warning: line {number} skipped: {error}", file=sys.stderr)
            continue
        records.append((day, amount))
    return records


def month_info(day):
    """Повертає (кількість днів у місяці, скільки днів лишилося після day)."""
    first = day.replace(day=1)
    # 1-ше число + 32 дні завжди потрапляє в наступний місяць
    next_first = (first + timedelta(days=32)).replace(day=1)
    return (next_first - first).days, (next_first - day).days - 1


def main():
    print_header()
    try:
        records = load_expenses(DATA)
    except (OSError, UnicodeDecodeError) as error:
        print(f"error: cannot read {DATA.name}: {error}", file=sys.stderr)
        sys.exit(1)
    if not records:
        print("error: no valid expenses", file=sys.stderr)
        sys.exit(1)

    first = min(day for day, _ in records)
    last = max(day for day, _ in records)
    days = (last - first).days + 1
    daily = {}
    for offset in range(days):
        day = first + timedelta(days=offset)
        daily[day] = math.fsum(amount for d, amount in records if d == day)

    print(f"period: {first:%d.%m.%Y} ({first:%A}) - {last:%d.%m.%Y} ({last:%A}), {days} days")
    print()
    print(f"{'weekday':<13}total")
    monday = date(2024, 1, 1)   # будь-який понеділок, щоб отримати назви днів
    for number in range(7):
        name = (monday + timedelta(days=number)).strftime("%A")
        total = math.fsum(amount for day, amount in records if day.weekday() == number)
        print(f"{name:<13}{total:.2f}")
    print()

    total = math.fsum(amount for _, amount in records)
    mean = total / days
    deviation = math.sqrt(math.fsum((value - mean) ** 2 for value in daily.values()) / days)
    top = max(daily, key=daily.get)
    month_days, left = month_info(last)

    print(f"{'total:':<14}{total:.2f}")
    print(f"{'per day:':<14}{mean:.2f} +- {deviation:.2f}")
    print(f"{'top day:':<14}{top:%d.%m.%Y} ({top:%A}), {daily[top]:.2f}")
    print(f"no-spend days: {sum(1 for value in daily.values() if value == 0)}")
    print(f"days in {last:%B}: {month_days}, left after {last:%d.%m}: {left}")
    print(f"month forecast: {mean * month_days:.2f}")


if __name__ == "__main__":
    main()
