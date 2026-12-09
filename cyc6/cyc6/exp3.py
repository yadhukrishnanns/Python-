filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        lines_list = [line.strip() for line in file]
    print("Lines stored in list:")
    print(lines_list)
except FileNotFoundError:
    print("File not found. Please check the file path.")
