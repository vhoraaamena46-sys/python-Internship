from pathlib import Path

file=Path("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\Day11\\pathlib-task\\task2.py")

if not file.exists():
    file.touch()
    print("File created") 
    
print("File size:",file.stat().st_size,"bytes") 
print("File suffix:",file.suffix)   