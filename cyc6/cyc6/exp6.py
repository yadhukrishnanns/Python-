import csv

filename = input("Enter CSV filename: ")
cols_input = input("Enter column indices to display (comma-separated, e.g., 0,2): ")
col_indices = [int(idx.strip()) for idx in cols_input.split(",")]

try:
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            selected = [row[i] for i in col_indices if i < len(row)]
            print(selected)
except FileNotFoundError:
    print("CSV file not found.")
