import requests 

#Download a web Pages 
response = requests.get('https://api.github.com')
print(response.status_code) #return 200

