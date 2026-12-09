class Publisher:
    def __init__(self, pub_id, pub_name):
        self.pub_id = pub_id
        self.pub_name = pub_name

    def display(self):
        print("Publisher ID   :", self.pub_id)
        print("Publisher Name :", self.pub_name)


class Book(Publisher):
    def __init__(self, pub_id, pub_name, title, author):
        super().__init__(pub_id, pub_name)
        self.title = title
        self.author = author

    def display(self):
        super().display()
        print("Book Title     :", self.title)
        print("Author         :", self.author)


class Python(Book):
    def __init__(self, pub_id, pub_name, title, author, price, no_of_pages):
        super().__init__(pub_id, pub_name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        super().display()
        print("Price          :", self.price)
        print("No. of Pages   :", self.no_of_pages)


pid = input("Enter Publisher ID: ")
pname = input("Enter Publisher Name: ")
title = input("Enter Book Title: ")
author = input("Enter Author Name: ")
price = float(input("Enter Book Price: "))
pages = int(input("Enter Number of Pages: "))

book = Python(pid, pname, title, author, price, pages)
print("\n--- Python Book Information ---")
book.display()
