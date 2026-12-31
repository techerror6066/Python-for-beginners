# to find the even numbers and odd numbers:

n=int(input("Enter range:"))
print("Even Numbers only")
for i in range (n+1):
    if i%2==0:
        print(i,end=", ") # end is use to display value is same line

print("\nOdd  Number only")
for i in range (n+1):
    if i%2 !=0:
        print(i, end=", ")
