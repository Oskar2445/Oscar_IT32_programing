import requests
import csv
import sys
from pathlib import Path

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

BASE_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

print(f"{NAME}, {GROUP}")

def get_rate(code):
    response = requests.get(
        BASE_URL,
        params={"valcode": code, "json": ""},
        timeout=10
    )
    response.raise_for_status()

    data = response.json()

    if not data:
        raise ValueError(f"Rate not found: {code}")

    return data[0]["rate"], data[0]["exchangedate"]


try:
    csv_path = Path(__file__).parent / "data" / "expenses.csv"

    total = 0.0

    with open(csv_path, encoding="utf-8") as file:
        for row in csv.reader(file, delimiter=";"):
            if not row or row[0].startswith("#") or len(row) != 4:
                continue

            total += float(row[2])

    usd, usd_date = get_rate("USD")
    eur, eur_date = get_rate("EUR")

    print("rate date:", usd_date)
    print(f"total: {total:.2f} UAH")
    print(f"USD: {total / usd:.2f}")
    print(f"EUR: {total / eur:.2f}")

except requests.RequestException as error:
    print(f"Network error: {error}", file=sys.stderr)
    sys.exit(1)
except (ValueError, KeyError) as error:
    print(f"Data error: {error}", file=sys.stderr)
    sys.exit(1)
