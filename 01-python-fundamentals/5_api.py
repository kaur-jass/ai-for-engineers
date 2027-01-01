import requests
 
latitude = 31.6340 # Amritsar, India
longitude = 74.8723

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m&timezone=Asia/Kolkata"

#Make the request to the API
#How it Works 
"""
1. You send a Request to the API endpoint (URL) using the requests.get() method.
2. The API processes your request and sends back a Response.
3. You receive the Response object, which contains the data you requested in json format.
4. You can then parse the JSON data using the .json() method to convert it into a Python dictionary for further processing and extract the specific Parts u needed. 
"""
response = requests.get(url)
response.raise_for_status()
data = response.json()
print(type(data)) #dict
times = data["hourly"]["time"]
temperatures = data["hourly"]["temperature_2m"]

#print the first 5 hours of temperature data
for time, temperature in zip(times[:5], temperatures[:5]):
    print(f"Time: {time}, Temperature: {temperature}°C")
