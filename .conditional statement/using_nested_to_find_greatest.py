#Find greatest number among three number using nested-if
n1=int(input("Enter your first number:"))
n2=int(input("Enter your second number:"))
n3=int(input("Enter your third number:"))

if n1 > n2:
    if n1 > n3:
        print(f"{n1} is greatest.")
    else:
        print(f"{n3} is greatest.")
else:
    if n2 > n3:
        print(f"{n2} is greatest number.")
        
    else:
        print(f"{n3} is greatest.")
