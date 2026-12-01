import requests
import sys
import argparse

NAME = "Teodorovych Oskar"
GROUP = "IT-32"

print(f"{NAME}, {GROUP}")

parser = argparse.ArgumentParser()
parser.add_argument(
    "--error",
    choices=["connection", "http", "timeout"],
    required=True
)

args = parser.parse_args()

if args.error == "connection":
    url = "https://this-domain-does-not-exist.invalid/"
    timeout = 10

elif args.error == "http":
    url = "https://bank.gov.ua/nonexistent-page"
    timeout = 10

else:
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
    timeout = 0.001

try:
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()

    print("Request successful")

except requests.Timeout as error:
    print(f"Timeout error: {error}", file=sys.stderr)
    sys.exit(1)

except requests.ConnectionError as error:
    print(f"Connection error: {error}", file=sys.stderr)
    sys.exit(1)

except requests.HTTPError as error:
    print(f"HTTP error: {error}", file=sys.stderr)
    sys.exit(1)

except requests.RequestException as error:
    print(f"Request error: {error}", file=sys.stderr)
    sys.exit(1)
