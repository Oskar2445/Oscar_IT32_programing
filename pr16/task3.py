import json
import sys
from pathlib import Path

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

print(f"{NAME}, {GROUP}")

base = Path(__file__).parent
settings_path = base / "settings.json"
expenses_path = base / "data" / "expenses.json"

default_settings = {
    "owner": NAME,
    "group": GROUP,
    "currency": "UAH",
    "monthly_limit": 6000,
    "categories": ["food", "transport", "fun"]
}

if not settings_path.exists():
    with open(settings_path, "w", encoding="utf-8") as file:
        json.dump(default_settings, file, indent=2, ensure_ascii=False)

    print("settings.json not found, default created")

else:
    try:
        with open(settings_path, "r", encoding="utf-8") as file:
            settings = json.load(file)

        with open(expenses_path, "r", encoding="utf-8") as file:
            expenses = json.load(file)

        spent = sum(item["amount"] for item in expenses)
        limit = settings["monthly_limit"]
        left = limit - spent

        print(
            f"limit: {limit:.2f} {settings['currency']}, "
            f"spent: {spent:.2f} {settings['currency']}, "
            f"left: {left:.2f} {settings['currency']}"
        )

    except json.JSONDecodeError as error:
        print(
            f"JSON error at line {error.lineno}: {error.msg}",
            file=sys.stderr
        )
        sys.exit(1)
