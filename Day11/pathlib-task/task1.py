from pathlib import Path

folder=Path("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\Day11\\pathlib-task\\task1.py")

if folder.exists():
    print("Folder already Exists")
    
else:
    folder.mkdir()
    print("Folder created successfully")    