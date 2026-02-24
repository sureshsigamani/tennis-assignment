import requests
import pandas as pd

API_KEY = "YOUR_API_KEY_HERE"

url = f"https://api.sportradar.com/tennis/trial/v2/en/tournaments.json?api_key={API_KEY}"

response = requests.get(url)

data = response.json()

rows = []

for t in data["tournaments"]:
    rows.append({
        "id": t["id"],
        "name": t["name"],
        "category": t["category"]["name"]
    })

df = pd.DataFrame(rows)

df.to_csv("tournaments.csv", index=False)

print("CSV file created")
