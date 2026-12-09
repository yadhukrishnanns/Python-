

source_file = input("Enter source filename: ")
dest_file = input("Enter destination filename: ")

try:
    with open(source_file, "r") as src, open(dest_file, "w") as dest:
        lines = src.readlines()
        for i in range(0, len(lines), 2):
            dest.write(lines[i])
    with open(dest_file, "r") as dest:
        file=dest.read()
        print(file)
    print(f"Odd lines successfully copied from '{source_file}' to '{dest_file}'.")
except FileNotFoundError:
    print("Source file not found.")
