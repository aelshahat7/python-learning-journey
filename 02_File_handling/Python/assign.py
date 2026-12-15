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
    my_file = open(file_path, "w")

    if number != 25:
        my_file.write(f"Elzero Web School => {number}")

    my_file.close()

print(len(os.listdir(folder_path)))

# Task 2: Append 50 lines to txt1.txt
file_path = os.path.join(folder_path, "txt1.txt")
my_file = open(file_path, "a")
my_file.write("\n")

for number in range(1, 51):
    my_file.write("Appended => Elzero Web School\n")

my_file.close()

# Task 3: Read and analyze txt1.txt
file_path = os.path.join(folder_path, "txt1.txt")
my_file = open(file_path, "r")
content = my_file.read()
my_file.close()

lines = content.splitlines()
print(f"Number of lines is {len(lines)}")

text = content.split()
print(f"Number of Word is {len(text)}")

length = content.replace(" ", "").replace("\n", "")
print(f"Number Of Chars Is => {len(length)}")

print(f'Number Of "l" Char Is => {content.count("l")}')

# Task 4: Delete txt41.txt through txt50.txt
for number in range(41, 51):
    file_name = f"txt{number}.txt"
    file_path = os.path.join(folder_path, file_name)
    os.remove(file_path)
