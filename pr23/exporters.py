import csv
import json
from abc import ABC, abstractmethod
from pathlib import Path
from html import escape


class Exporter(ABC):
    @abstractmethod
    def export(self, expenses, path):
        """Write expenses to the file at path."""

    @abstractmethod
    def extension(self):
        """Return file extension without dot."""

    def target(self, name):
        return Path(f"{name}.{self.extension()}")


class CsvExporter(Exporter):
    def extension(self):
        return "csv"

    def export(self, expenses, path):
        path = Path(path)
        records = [expense.to_dict() for expense in expenses]

        fields = ["date", "category", "amount", "comment"]

        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)

        return len(records)


class JsonExporter(Exporter):
    def extension(self):
        return "json"

    def export(self, expenses, path):
        path = Path(path)
        records = [expense.to_dict() for expense in expenses]

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                records,
                file,
                ensure_ascii=False,
                indent=2
            )

        return len(records)


class TxtExporter(Exporter):
    def extension(self):
        return "txt"

    def export(self, expenses, path):
        path = Path(path)
        records = [expense.to_dict() for expense in expenses]

        with path.open("w", encoding="utf-8") as file:
            file.write(
                "DATE         CATEGORY          AMOUNT       COMMENT\n"
            )
            file.write("-" * 65 + "\n")

            for item in records:
                file.write(
                    f"{item['date']:<12} "
                    f"{item['category']:<18} "
                    f"{item['amount']:>8.2f} "
                    f"{item['comment']}\n"
                )

        return len(records)


class HtmlExporter(Exporter):
    def extension(self):
        return "html"

    def export(self, expenses, path):
        path = Path(path)
        records = [expense.to_dict() for expense in expenses]

        with path.open("w", encoding="utf-8") as file:
            file.write("""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<title>Expense report</title>
<style>
body { font-family: Arial, sans-serif; margin: 30px; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #999; padding: 9px; text-align: left; }
th { background: #e8e8e8; }
tr:nth-child(even) { background: #f5f5f5; }
</style>
</head>
<body>
<h1>Звіт про витрати</h1>
<p>Teodorovych Oskar, IT-32</p>
<table>
<thead>
<tr>
<th>Дата</th><th>Категорія</th>
<th>Сума</th><th>Коментар</th>
</tr>
</thead>
<tbody>
""")

            for item in records:
                file.write("<tr>")
                file.write(f"<td>{escape(str(item['date']))}</td>")
                file.write(f"<td>{escape(str(item['category']))}</td>")
                file.write(f"<td>{item['amount']:.2f}</td>")
                file.write(f"<td>{escape(str(item['comment']))}</td>")
                file.write("</tr>\n")

            file.write("""
</tbody>
</table>
</body>
</html>
""")

        return len(records)
