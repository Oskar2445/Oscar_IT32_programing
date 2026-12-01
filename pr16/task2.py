import json
from pathlib import Path
from datetime import date

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

print(f"{NAME}, {GROUP}")

base = Path(__file__).parent
source = base / "data" / "expenses.json"
destination = base / "data" / "expenses_updated.json"

with open(source, "r", encoding="utf-8") as file:
    records = json.load(file)

new_record = {
    "date": date.today().isoformat(),
    "category": "food",
    "amount": 50.0,
    "comment": "new expense"
}

records.append(new_record)
added = 1

old_count = len(records)
records = [record for record in records if record["amount"] >= 10]
deleted = old_count - len(records)

with open(destination, "w", encoding="utf-8") as file:
    json.dump(records, file, indent=2, ensure_ascii=False)

print(f"added: {added}")
print(f"deleted: {deleted}")
