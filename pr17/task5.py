import requests
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

base = Path(__file__).parent
cache_dir = base / "cache"
cache_path = cache_dir / "rates.json"

print(f"{NAME}, {GROUP}")

try:
    cache_dir.mkdir(exist_ok=True)

    use_cache = False

    if cache_path.exists():
        with open(cache_path, "r", encoding="utf-8") as file:
            cached = json.load(file)

        fetched_at = datetime.fromisoformat(
            cached["fetched_at"]
        )

        age = (
            datetime.now(timezone.utc) - fetched_at
        ).total_seconds()

        if 0 <= age < 3600:
            rates = cached["rates"]
            use_cache = True
            print(f"source: cache (age {int(age)} s)")

    if not use_cache:
        response = requests.get(
            URL,
            params={"json": ""},
            timeout=10
        )

        response.raise_for_status()
        rates = response.json()

        cached = {
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "rates": rates
        }

        with open(cache_path, "w", encoding="utf-8") as file:
            json.dump(cached, file, indent=2, ensure_ascii=False)

        print("source: api (cache saved)")

except requests.RequestException as error:
    print(f"Network error: {error}", file=sys.stderr)
    sys.exit(1)

except (ValueError, KeyError, OSError) as error:
    print(f"Cache error: {error}", file=sys.stderr)
    sys.exit(1)
