# check palindrome of given string
# using string slice
string=input("Enter string:")

reverse=string[::-1]  # [start:stop:step] start is empty it start from last because step value is -ve and stop and last because there is empty
if reverse==string:
    print("Given string is palindrome")
else:
    print("Given string isnot palindrome")
# using loop      
print("\n\n---Alternative method---")
rev=""
for i in string:
    rev=i+rev
if rev==string:
    print("Given string is palindrome")
else:
    print("Given string isnot palindrome")
    
