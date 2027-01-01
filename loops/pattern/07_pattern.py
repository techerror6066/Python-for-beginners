#    *
#   * *  
#  * * *
# * * * *

for i in range(1,5):
    for k in range(4-i):
        print(" ",end="")  # give single space
    for j in range(i):       
        print("*",end=" ")
           
           
    print("")
# string repitation method
for i in range(1,5):
    print("  "*(4-i)+"*"*i)
