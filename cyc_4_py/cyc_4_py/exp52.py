import math
n=int(input("Enter the limit: "))
sum=0
for i in range(1,n+1):
	s=i**i/math.factorial(i)
	sum+=s
print(sum)
