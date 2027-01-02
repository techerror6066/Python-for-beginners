# string concatation
first="Hello"
second="World"
print(first +" "+second)


# string are immutable
name="Python"


# this will produce error
name[0]="p"
print(name)

# instead
name="J"+name[1:]
print(name)
