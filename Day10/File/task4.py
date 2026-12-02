# Reading content from input.txt
with open("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\day06\\File\\input.txt", "r") as file:
    content = file.read()

# Writing content into copy.txt
with open("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\day06\\File\\copy.txt", "w") as file:
    file.write(content)

print("File copied successfully!")