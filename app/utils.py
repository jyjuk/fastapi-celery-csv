import requests
import csv


def fetch_users():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    response.raise_for_status()
    return response.json()


def save_to_csv(users, filename="data/user.csv"):
    with open(file=filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "name", "email"])
        writer.writeheader()
        for user in users:
            writer.writerow(
                {
                    "id": user["id"],
                    "name": user["name"],
                    "email": user["email"]
                }
            )
