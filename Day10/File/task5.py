# Opening the text file
with open("C:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\day10\\File\\input.txt", "r") as file:
    content = file.read()

# Counting total words
words = content.split()
total_words = len(words)

# Printing the result
print("Total number of words:", total_words)