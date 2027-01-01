# * * * * * *
# *         *
# *         *
# * * * * * *
print("String repetition method:")
for i in range(1,5):
    if i==1 or i==4:
        print("* "*6)
    else:
        print("* "+"  "*4+"*")  
      
print("Alternative method:")
for i in range(1,5):
    if i==1 or i==4:
        for j in range(1,7):
            print("*", end=" ")
    else:
        print("*",end=" ")
        for k in range(1,5):
            print(" ",end=" ")
        print("*",end="")
        

    print("")
  
print("Alternative method/:")
for i in range(4):
    for j in range(6):
        if i == 0 or i == 3 or j == 0 or j == 5:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
