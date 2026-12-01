import json
from datetime import date
from pathlib import Path

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

print(f"{NAME}, {GROUP}")

base = Path(__file__).parent

original = {
    "name": "Expense report",
    "created": date.today(),
    "updated": date(2026, 9, 21)
}

# Спроба серіалізації без обробки date

try:
    json.dumps(original)
except TypeError as error:
    print("TypeError:", error)


# Спосіб 1. Використання default

def date_serializer(value):
    if isinstance(value, date):
        return value.isoformat()

    raise TypeError(f"Unsupported type: {type(value)}")


json_text = json.dumps(
    original,
    default=date_serializer,
    indent=2,
    ensure_ascii=False
)

print("Method 1:")
print(json_text)


# Спосіб 2. Власне перетворення дат

def convert_dates_to_strings(data):
    result = {}

    for key, value in data.items():
        if isinstance(value, date):
            result[key] = value.isoformat()
        else:
            result[key] = value

    return result


def convert_strings_to_dates(data):
    result = {}

    for key, value in data.items():
        if key in ("created", "updated"):
            result[key] = date.fromisoformat(value)
        else:
            result[key] = value

    return result


converted = convert_dates_to_strings(original)

path = base / "dates.json"

with open(path, "w", encoding="utf-8") as file:
    json.dump(converted, file, indent=2, ensure_ascii=False)

with open(path, "r", encoding="utf-8") as file:
    loaded = json.load(file)

restored = convert_strings_to_dates(loaded)

print("Method 2:")
print(restored)

print("Data matches:", restored == original)
print("Date restored:", isinstance(restored["created"], date))
