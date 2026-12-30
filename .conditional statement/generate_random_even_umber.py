import random  # random is built in function used to generate random number
n=int(input("Enter your number:"))
even=random.randrange(0,n,2) # this tells start, end, and step value
print("it prints the random even number only up to",n)
print(f"Random even number is:{even}")
