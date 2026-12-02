# Reading the file line by line
with open("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\day06\\File\\my_story.txt", "r") as file:
    for line in file:
        line = line.strip()
        print(line, "Length:", len(line))