
import requests
import time

# List of URLs
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

# Loop through each URL
for url in urls:
    response = requests.get(url)

    print("URL:", url)
    print("Status Code:", response.status_code)

    # Wait for 2 seconds
    time.sleep(2)

print("All requests completed!")
