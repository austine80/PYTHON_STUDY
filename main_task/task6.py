#Write a program that lets the user input a password. Give them only 4 attempts to check the passwords entered against “admin@123”. If the password is correct access is granted. After you show them a message , the account is blocked.
password = "admin@123"

for attempt in range(1,5):
    user_input = input("Enter password: ")
    if user_input == password:
        print("Access granted ")
        break
    else:
        remaining_attempt= 4-attempt
        if remaining_attempt==0:
            print("Account blocked")

        else:
            print(f'wrong password: Try again you have {remaining_attempt} remaining attempts')