"""Read a text file and print its line, word, and character counts."""

import os


file_path = os.path.join(os.path.dirname(__file__), "txt1.txt")

with open(file_path, "r", encoding="utf-8") as my_file:
    content = my_file.read()

lines = content.splitlines()
print(len(lines))

words = content.split()
print(len(words))

print(content.count("l"))
