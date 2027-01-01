#to print following pattern
# 1
# 2 3
# 4 5 6 
# 7 8 9 10
s=0
for i in range(1,5):
      for j in range(i):
           s+=1
           print(s,end=" ")
           
      print("")
