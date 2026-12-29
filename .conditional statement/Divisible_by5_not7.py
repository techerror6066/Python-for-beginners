# To check the given number is exactly divisible by 5 but not by 7
n=int(input("Enter number:"))
if n%5==0 and n%7!=0:
    print(f"{n} is divisible by only 5.")
else:
    print(f"{n} is divisible by both 5 and 7 or not by 5 and 7")