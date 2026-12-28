# simple calculator using two number

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))

o=input("Enter this operator +, -, *,  /:")

if o == "+":
    print("Sum:",a+b)
elif o== "-":
    print("subtraction:",a-b)
elif o=="*":
    print("multiplication:",a*b)
elif o=="/":
    print("Division:",a/b)
else:
    print("Invalid operator. TRY AGAIN")
