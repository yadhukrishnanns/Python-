n=int(input("Enter the limit: "))
ml=lambda a:a%3==0
for i in range(1,n+1):
	if ml(i):
		print(i)
