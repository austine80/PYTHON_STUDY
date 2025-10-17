#Write a program that takes the email and password as input from a user and checks if they are equal to “admin@mail.com” and password is “Admin@123”, if so then print “Login is Successful” and if not print “Invalid username or password”. ONLY accept 3 tries after which it notifies you that you have been blocked.

def login_system():
    correct_email = "admin@mail.com"
    correct_password = "Admin@123"

    for attempt in range(3):
        email = input("Enter email: ")
        password = input("Enter password: ")

        if email == correct_email and password == correct_password:
            print("Login is Successful")
            return
        else:
            print("Invalid username or password")

    # This runs only if all 3 attempts failed
    print("You have been blocked after 3 failed attempts.")


# Call the function
login_system()