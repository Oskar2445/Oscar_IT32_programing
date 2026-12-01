import requests
import sys

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

print(f"{NAME}, {GROUP}")

try:
    response = requests.get(
        URL,
        params={"json": ""},
        timeout=10
    )
    response.raise_for_status()

    rates = response.json()

    print("status:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("currencies:", len(rates))

    for code in ("USD", "EUR"):
        currency = next(
            (item for item in rates if item["cc"] == code),
            None
        )

        if currency:
            print(
                f"{code}: {currency['rate']:.4f} UAH, "
                f"date: {currency['exchangedate']}"
            )

except requests.RequestException as error:
    print(f"Network error: {error}", file=sys.stderr)
    sys.exit(1)
