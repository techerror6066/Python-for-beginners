# To check palindrome or not of given number.
num=int(input("Enter number:"))
temp=num
rev=0
while temp!=0:
    rem=temp%10
    rev=rev*10+rem
    temp//=10
if num==rev:
    print("Given number is palindrome.")
else:
    print("Given number is not palindrome.")


