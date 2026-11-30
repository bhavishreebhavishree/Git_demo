def login():
    user = input("Enter username: ")
    password = input("Enter password: ")

    if user == "admin" and password == "password":
        print("Login successful!")
    else:
        printf("Invalid credentials. Please try again.")

login()