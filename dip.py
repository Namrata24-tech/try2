def login():
    hardcoded_password = "OpenSesame"
    
    attempts = 3
    while attempts > 0:
        user_password = input("Please enter the password: ")
        if user_password == hardcoded_password:
            print("Welcome! Access granted.")
            return True
        else:
            attempts -= 1
            print(f"Wrong password. You have {attempts} attempts left.")
    
    print("Access denied. Too many failed attempts.")
    return False

# Run the login function
login()
