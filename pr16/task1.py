import csv
import json
from pathlib import Path

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

print(f"{NAME}, {GROUP}")

base = Path(__file__).parent
csv_path = base / "data" / "expenses.csv"
json_path = base / "data" / "expenses.json"

records = []

with open(csv_path, "r", encoding="utf-8") as file:
    for row in csv.reader(file, delimiter=";"):
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        date, category, amount, comment = row

        records.append({
            "date": date,
            "category": category,
            "amount": float(amount),
            "comment": comment
        })

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(records, file, indent=2, ensure_ascii=False)

size = json_path.stat().st_size

print(f"records: {len(records)}")
print(f"saved: data/expenses.json ({size} bytes)")
