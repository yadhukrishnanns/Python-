import csv

filename = input("Enter CSV filename: ")

try:
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
except FileNotFoundError:
    print("CSV file not found.")

