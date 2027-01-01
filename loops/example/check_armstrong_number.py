# to check the given number is armstorn or not
import math
num=int(input("Enter your number:"))

temp=num
sos=0
while temp!=0:
     rem=temp%10
     sos+=pow(rem,3)
     temp //=10    # //= gives the integer value in python

if num==sos:
     print("Given number is Armstrong numbers:")
else:
     print("Given number isnot armstrong numbers.")
     
