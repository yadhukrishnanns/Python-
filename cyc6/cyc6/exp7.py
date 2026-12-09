import csv

filename = input("Enter CSV filename to create (e.g., students.csv): ")
n = int(input("Enter number of records: "))

data = []
fieldnames = ["RollNo", "Name", "Marks"]

for _ in range(n):
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    data.append({"RollNo": roll, "Name": name, "Marks": marks})


with open(filename, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)

print(f"\nData written to '{filename}'. Reading back content:\n")

with open(filename, "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
