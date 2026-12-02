
import requests
from bs4 import BeautifulSoup

url = "https://www.iana.org/help/example-domains"

response = requests.get(url, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Print page title
print("Page Title:", soup.title.get_text(strip=True))

# Extract all link destinations
links = soup.find_all("a")

for link in links:
    print("Link URL:", link.get("href"))
