
import requests

# Website URL
url = "https://httpbin.org/headers"

# Custom User-Agent
headers = {
    "User-Agent": "MyStudyBot/1.0"
}

# Send GET request
response = requests.get(url, headers=headers)

# Parse JSON response
data = response.json()

# Print received User-Agent
print("Server received User-Agent:")
print(data["headers"]["User-Agent"])

# Verify User-Agent
if data["headers"]["User-Agent"] == "MyStudyBot/1.0":
    print("Success! Custom User-Agent received.")
else:
    print("Custom User-Agent not received.")
