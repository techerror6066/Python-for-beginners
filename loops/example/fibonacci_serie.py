# To find the fibonacci series up to nth term.

term=int(input("Enter the term :"))
a=0
b=1
print("The fibonacci series is:")
print(a,b,end=" ") 
for i in range (term-2):  # term-2 is use because first 2 term are already print a, b
    fibo=a+b
    print(fibo,end=" ")
    a=b
    b=fibo
   
