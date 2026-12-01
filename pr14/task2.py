import csv
from pathlib import Path
from tabulate import tabulate

print("Oskar Teodorovych, IT-32")

csv_path = Path("data/expenses.csv") if Path("data/expenses.csv").exists() else Path("expenses.csv")
stats = {}

with csv_path.open("r", encoding="utf-8", newline="") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        parts = [p.strip() for p in next(csv.reader([line]))]
        if len(parts) < 3:
            continue

        if parts[0].lower() == "date" and parts[1].lower() == "category":
            continue

        category = parts[1]
        raw_amount = parts[2].replace(" ", "").replace(",", ".")
        amount = float(raw_amount)

        if category not in stats:
            stats[category] = {"count": 0, "total": 0.0}
        stats[category]["count"] += 1
        stats[category]["total"] += amount

rows = []
total_count = 0
total_sum = 0.0

for category, data in stats.items():
    cnt = data["count"]
    tot = data["total"]
    total_count += cnt
    total_sum += tot
    rows.append([category, cnt, f"{tot:.2f}"])

rows.append(["TOTAL", total_count, f"{total_sum:.2f}"])

print(tabulate(rows, headers=["category", "count", "total"], tablefmt="github"))
