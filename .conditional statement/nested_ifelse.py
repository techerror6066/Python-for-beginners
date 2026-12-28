# username and password cheacking
username=input("Enter username:")
password=input("Enter password:")

if username == "Admin":
    if password=="admin@123":
        print("Login successfully")
    else:
        print("Incorrect password:")
else:
    print("Incorrect username:")