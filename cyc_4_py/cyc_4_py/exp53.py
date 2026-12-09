def comp(st1,st2,n):
	if(st1[:n]==st2[:n]):
		return True
	else:
		return False
a=input("Enter string 1: ")
b=input("Enter string 2: ")
n=int(input("Enter limit:  "))
if(comp(a,b,n)):
	print("TRUE")
else:
	print("FALSE")
