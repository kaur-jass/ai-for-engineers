import requests

def get_weather_data(latitude, longitude):
    """Fetch weather data from the Open-Meteo API for the given latitude and longitude."""
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m&timezone=Asia/Kolkata"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data["hourly"]["temperature_2m"], data["hourly"]["time"]


#Get tempperature for different locations
Locations = {
    "Amritsar": (31.6340, 74.8723),
    "New York": (40.7128, -74.0060),
    "London": (51.5074, -0.1278),
    "Tokyo": (35.6895, 139.6917),
}       

print("Weather Data for Different Locations:")
for city, (lat, lon) in Locations.items():
    temperatures, times = get_weather_data(lat, lon)
    print(f"\nCity: {city}")
    for time, temperature in zip(times[:5], temperatures[:5]):
        print(f"Time: {time}, Temperature: {temperature}°C")
