class BankAccount:
    def __init__(self, name, acc_no, acc_type, balance=0.0):
        self.name = name
        self.acc_no = acc_no
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. Updated Balance: {self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Invalid withdrawal amount.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. Updated Balance: {self.balance}")

    def display(self):
        print("\n--- Account Details ---")
        print("Depositor Name :", self.name)
        print("Account Number :", self.acc_no)
        print("Account Type   :", self.acc_type)
        print("Balance        :", self.balance)


name = input("Enter depositor name: ")
acc_no = input("Enter account number: ")
acc_type = input("Enter account type (Savings/Current): ")
bal = float(input("Enter initial balance: "))

account = BankAccount(name, acc_no, acc_type, bal)
account.display()

dep = float(input("\nEnter amount to deposit: "))
account.deposit(dep)

wit = float(input("Enter amount to withdraw: "))
account.withdraw(wit)

account.display()
