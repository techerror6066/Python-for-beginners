# To find multiplication table
print("To Find the multiplication table of given number:")
num=int(input("Enter your number:"))
print(f"Multiplication table of {num} is:")
for i in range(1,11):
    print(f"{num} X {i} = {num*i}")
