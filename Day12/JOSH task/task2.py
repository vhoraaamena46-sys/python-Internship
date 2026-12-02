
import requests

url = "https://jsonplaceholder.typicode.com/users/5"

response = requests.get(url)

if response.status_code == 200:
    user = response.json()

    print("User Details")
    print("--------------------")
    print("User Name:", user["name"])
    print("Company Name:", user["company"]["name"])

else:
    print("Failed to fetch user details")
