# Take three inputs from a user, separately. Print the largest of the numbers.
# Hint: Determine what type of data is taken in as input.
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

# Find the largest number
if num1 >num2 and num1 >num3:
    print("The largest number is",num1)
elif num2 >num1 and num2 >num3:
    print("The largest number is",num2)
else:
    print("The largest number is",num3)

# 2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”, if the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
temperature = float(input("Enter the temperature in °C: "))
if temperature > 30:
    print("The temperature is too high")
elif temperature > 15:
    print("Normal temperature")
else:
    print("Cold temperature")

# 3.	Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print "Conditions not met"
# Assign values (you can also take input if needed)
x = int(input("Enter value for x: "))
y = int(input("Enter value for y: "))

# Check conditions
if x>= 10 and x<=20 and y > 100:
    print("Conditions met")
else:
    print("Conditions not met")
  
# 4. Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"
# Take password input from user
password = input("Enter password: ")
correct_password="secret123"

# Check condition
if password == correct_password:
    print("Access granted")
else:
    print("Access denied")


# 5. Write a Python program that checks if a variable student_score is greater than 90. If true, check if the attendance is greater than 80. If both conditions are true, print "Excellent student", otherwise print "Good score, but attendance needs improvement"
# Take inputs from the user
student_score = int(input("Enter student score: "))
attendance = int(input("Enter attendance percentage: "))

# First check score
if student_score > 90:
    # Then check attendance
    if attendance > 80:
        print("Excellent student")
    else:
        print("Good score, but attendance needs improvement")
else:
    print("Score is not above 90")