import csv
from pathlib import Path

from expense import Expense
from exporters import CsvExporter, JsonExporter, TxtExporter


print("Teodorovych Oskar, IT-32")

BASE = Path(__file__).parent
CSV_PATH = BASE / "data" / "expenses.csv"


def load_expenses(path):
    expenses = []

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#"):
                continue

            if len(row) != 4:
                continue

            expenses.append(
                Expense(row[0], row[1], row[2], row[3])
            )

    return expenses


expenses = load_expenses(CSV_PATH)

exporters = [
    CsvExporter(),
    JsonExporter(),
    TxtExporter()
]

for exporter in exporters:
    path = BASE / exporter.target("report").name
    count = exporter.export(expenses, path)

    print(
        f"saved: {path.name} ({count} records)"
    )

print("\nAll exporters use the same interface.")
