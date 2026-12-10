import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
print("Status:", response.status_code)
if response.status_code == 200:
    user = response.json()
    print("User:",user)
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
else:
    print("Request failed")

url1 = "https://jsonplaceholder.typicode.com/users/9999"
response1 = requests.get(url1)
print("Status of response1:", response1.status_code)
if response1.status_code == 200:
    print("Response1:",response1.json())
else:
    print("Request failed")
