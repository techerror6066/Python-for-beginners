#to print following pattern
#       *
#     * *  
#   * * *
# * * * *

for i in range(1,5):
    for k in range(4-i):
        print("  ",end="")  # give double space
    for j in range(i):       
        print("*",end=" ")
           
           
    print("")
