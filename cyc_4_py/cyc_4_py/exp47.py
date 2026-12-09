
def add(num1, num2):
        return num1+num2

def sub(num1, num2):
        return num1-num2

def mult(num1, num2):
        return num1*num2

def divide(num1, num2):
	if(num2 == 0):
		print("Cannot divide by 0")
		return
	return num1/num2

def mod(num1, num2):
	if(num2 == 0):
                print("Cannot modulus by 0")
                return

	return num1%num2


print("-----MENU CALCULATOR-----")
print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Modulus\n6. Stop")

while(True):
	while(True):
		choice = int(input("Enter choice: "))
		if(choice > 6 or choice < 1):
			print("Invalid choice. Enter a choice from 1 to 6")
		else:
			break
	
	if(choice == 6):
		print("Exiting..")
		break;

	num1 = int(input("Enter first number: "))
	num2 = int(input("Enter second number: "))

	if(choice == 1):
		print("Sum = ",add(num1, num2))
	elif(choice == 2):
		 print("Difference = ",sub(num1, num2)) 
	elif(choice == 3):
		print("Product = ",mult(num1, num2))
	elif(choice == 4):
		print("Division = ",divide(num1, num2))
	elif(choice == 5):
		print("Modulus = ",mod(num1, num2))
	

