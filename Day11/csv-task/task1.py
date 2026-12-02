from pathlib import Path

folder = Path("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\Day11\\csv-task\\task1.py")

if folder.exists():
    print("Folder already exists")
else:
    folder.mkdir(parents=True)
    print("Folder created successfully")