n = int(input("Enter the limit for fibonacci series: "))

def Fib(n):
	if n <= 1:
		return n
	else:
		return Fib(n - 1) + Fib(n - 2)

if(n < 1):
	print("Enter a positive number")
else:
	print(f"Fibonacci series upto {n}: ")
	for i in range(n):
		print(Fib(i), end=" ")
print("")
