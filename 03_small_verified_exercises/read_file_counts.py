import os

file_path = os.path.join(os.path.dirname(__file__), "txt1.txt")
my_file = open(file_path, "r")
content = my_file.read()

lines = content.splitlines()
print(len(lines))

text = content.split()
print(len(text))

print(content.count("l"))

my_file.close()
