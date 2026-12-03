
from bs4 import BeautifulSoup

html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

# Parse HTML
soup = BeautifulSoup(html_content, "html.parser")

# Find name using ID
name = soup.find(id="name").text

# Find role using class name
role = soup.find(class_="role").text

# Print results
print("Name:", name)
print("Role:", role)
print("Location:", soup.find(class_="location").text)
