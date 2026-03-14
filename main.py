import requests

response = requests.get("https://httpbin.org/get")
print('Request response: ')
print(response)

print(response.json)