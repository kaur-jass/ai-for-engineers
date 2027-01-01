
# Working with data in Python

import requests
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
print("Today's date:", today)

week_ago = today - timedelta(days=7)
print("Date a week ago:", week_ago)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

print("Start date for API:", start_date)
print("End date for API:", end_date)

# Get Paris weather for past week
url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=48.85"
    "&longitude=2.35"
    "&hourly=temperature_2m"
    "&past_days=7"
    "&timezone=Europe/Paris"
)

response = requests.get(url)
response.raise_for_status()

data = response.json()

times = data['hourly']['time']
temperatures = data['hourly']['temperature_2m']

for time, temp in zip(times, temperatures):
    print(f"Time: {time}, Temperature: {temp}°C")
