import csv
import json
import os

import requests
from dotenv import load_dotenv

# Load the secret from .env instead of writing it in the code
load_dotenv()
api_key = os.getenv("API_KEY")
print("API key loaded:", api_key is not None)

# Read the CSV
with open("data/employees.csv", newline="") as file:
    rows = list(csv.DictReader(file))
for row in rows:
    row["id"] = int(row["id"])
    row["salary"] = int(row["salary"])

# Write JSON
with open("data/employees.json", "w") as file:
    json.dump(rows, file, indent=2)

# Write high earners
high = [row for row in rows if row["salary"] > 50000]
with open("data/high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(high)

print(f"Rows read: {len(rows)} | High earners: {len(high)}")

BASE_URL = "https://jsonplaceholder.typicode.com"

try:
    response = requests.get(f"{BASE_URL}/users", timeout=5)
    response.raise_for_status()
    users = response.json()

    result = []
    for user in users[:3]:
        print(f"{user['id']} - {user['name']} - {user['email']}")
        # .get() avoids a crash if a nested field is missing
        result.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name"),
        })

    with open("data/users.json", "w") as file:
        json.dump(result, file, indent=2)

    missing = requests.get(f"{BASE_URL}/users/9999", timeout=5)
    if missing.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Error: the request timed out")
except requests.exceptions.ConnectionError:
    print("Error: could not connect, check your internet")
except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)