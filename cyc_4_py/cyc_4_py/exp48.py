def is_prime(n):
   if n<2:
      return False
  
   else:
      for i in range(2,int(n/2)):
         if n%i==0:
            return False
      return True

n=int(input("Enter a number : "))
count=0
num=2

while count<n:
    if is_prime(num):
        count+=1
    num+=1


print("Nth prime number : ",num-1)


