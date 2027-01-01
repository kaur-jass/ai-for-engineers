
# Working with data in Python

import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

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
    "&daily=temperature_2m_max,temperature_2m_min"
    "&past_days=7"
    "&timezone=Europe/Paris"
)

response = requests.get(url)
response.raise_for_status()

data = response.json()

times = data['daily']['time']
temperatures = data['daily']['temperature_2m_max']

for time, temp in zip(times, temperatures):
    print(f"Time: {time}, Temperature: {temp}°C")
#--------------------------------

#Extract the daily data
daily_data = data['daily']

# Create a DataFrame
df = pd.DataFrame({
    'date' : daily_data['time'],
    'max_temp' : daily_data['temperature_2m_max'], 
    'min_temp' : daily_data['temperature_2m_min'],
})

df['date'] = pd.to_datetime(df['date'])
print(df)

#------------------------------
#visualize the data using matplotlib
#Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temperature')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temperature')

#Add Labels and Titles 
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart.png')
plt.show()

#------------------------------

# Save to a CSV File 
#create data folder if it doesn't exist

if not os.path.exists('data'):
    os.makedirs('data')

# Save the DataFrame to a CSV file
df.to_csv('data/paris_weather.csv', index=False)
print("Data saved to data/paris_weather.csv")



"""
-> Connected to a real Api 
-> Worked with Dates and Time
-> Processed Data with Pandas 
-> Created a Visualisation 
-> Handled Files and Folders
-> Saved ur Results to a Csv File 

"""