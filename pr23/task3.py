import csv
from pathlib import Path

from expense import Expense
from exporters import Exporter, HtmlExporter


# Незавершена реалізація: метод export відсутній
class IncompleteHtmlExporter(Exporter):
    def extension(self):
        return "html"


print("Teodorovych Oskar, IT-32")

print("Trying incomplete HTML exporter:")

try:
    incomplete = IncompleteHtmlExporter()
except TypeError as error:
    print("error:", error)


def load_expenses(path):
    expenses = []

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#"):
                continue

            if len(row) == 4:
                expenses.append(
                    Expense(row[0], row[1], row[2], row[3])
                )

    return expenses


base = Path(__file__).parent
expenses = load_expenses(base / "data" / "expenses.csv")

# Повна реалізація HTML-експортера
exporter = HtmlExporter()
path = base / exporter.target("report").name
count = exporter.export(expenses, path)

print(f"\nsaved: {path.name} ({count} records)")
print("Open report.html in your browser.")
