"""Create, append to, inspect, and delete assignment text files."""

import os


# Task 1: Create 50 text files
print(os.getcwd())
print(os.path.dirname(__file__))
print(os.path.basename(__file__))

folder_path = os.path.dirname(__file__)

for number in range(1, 51):
    if number == 25:
        file_name = "special-text.txt"
    else:
        file_name = f"txt{number}.txt"

    file_path = os.path.join(folder_path, file_name)
    with open(file_path, "w", encoding="utf-8") as my_file:
        if number != 25:
            my_file.write(f"Elzero Web School => {number}")

print(len(os.listdir(folder_path)))

# Task 2: Append 50 lines to txt1.txt
file_path = os.path.join(folder_path, "txt1.txt")
with open(file_path, "a", encoding="utf-8") as my_file:
    my_file.write("\n")

    for _ in range(50):
        my_file.write("Appended => Elzero Web School\n")

# Task 3: Read and analyze txt1.txt
file_path = os.path.join(folder_path, "txt1.txt")
with open(file_path, "r", encoding="utf-8") as my_file:
    content = my_file.read()

lines = content.splitlines()
print(f"Number of lines is {len(lines)}")

words = content.split()
print(f"Number of Word is {len(words)}")

content_without_spaces = content.replace(" ", "").replace("\n", "")
print(f"Number Of Chars Is => {len(content_without_spaces)}")

print(f'Number Of "l" Char Is => {content.count("l")}')

# Task 4: Delete txt41.txt through txt50.txt
for number in range(41, 51):
    file_name = f"txt{number}.txt"
    file_path = os.path.join(folder_path, file_name)
    os.remove(file_path)
