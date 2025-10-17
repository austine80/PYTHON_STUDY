#if statement
if 10>20:
    print('10 is greater than')
else:
    print('10 is not greater')

number=10
if number%2==0:
    print('even number')
else:
    print('odd number')

#finds the largest of two numbers
a=15
b=30
if a > b:
    print('a is larger')
else:
    print('b is larger')

#take age from input check if age is greater than 18 display you are an adult otherwise display you are young
age=input('enter your age: ')
age=int(age)
if age > 18:
    print("You are an adult")
else:
    print("You are a minor")

#password match
password='1234'
confirm='134'

#if the password match display passwords match otherwise display passwords do not match
password = '1234'
confirm = '134'

if password == confirm:
    print("Passwords match")
else:
    print("Passwords do not match")