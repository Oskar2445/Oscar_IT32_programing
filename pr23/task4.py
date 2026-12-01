import csv
import sys
from pathlib import Path

from expense import Expense
from exporters import (
    CsvExporter,
    JsonExporter,
    TxtExporter,
    HtmlExporter
)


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


# Реєстр доступних форматів
exporters = {
    "csv": CsvExporter(),
    "json": JsonExporter(),
    "txt": TxtExporter(),
    "html": HtmlExporter()
}


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: python task4.py "
            "<csv|json|txt|html>",
            file=sys.stderr
        )
        return 2

    format_name = sys.argv[1].lower()

    if format_name not in exporters:
        available = ", ".join(exporters.keys())
        print(
            f"Unknown format: {format_name}",
            file=sys.stderr
        )
        print(
            f"Available formats: {available}",
            file=sys.stderr
        )
        return 2

    expenses = load_expenses(CSV_PATH)
    exporter = exporters[format_name]

    path = BASE / exporter.target("report").name
    count = exporter.export(expenses, path)

    print(f"saved: {path.name} ({count} records)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
