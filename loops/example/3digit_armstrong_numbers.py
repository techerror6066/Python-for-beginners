# Print 3 digit armstorng number only (means 100 to 999)
import math

print("The 3 digit armstorng numbers are:")
for i in range(100,1000):
     temp=i
     sos=0
     while temp!=0:
          rem=temp%10
          sos=sos+pow(rem, 3)
          temp//=10
     if i==sos:
          print(i,end=", ")
