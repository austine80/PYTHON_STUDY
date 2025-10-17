#1. Write a program that displays a numbers 1 to 50 inside a list.
numbers = list(range(1, 51))
print(numbers)

#2. From 1 above display the ones divisible by 7 or 5 inside a list.
divisible = [n for n in numbers if n % 7 == 0 or n % 5 == 0]
print(divisible)

#3. Find sum and average of values in the range between 10 to 40.
numbers = list(range(10, 41))
# Calculate sum
total = sum(numbers)
# Calculate average
average = total / len(numbers)
print("Sum:", total)
print("Average:", average)

# 4. Put in a list the first 10 odd numbers between 10 to 50. 
# Odd numbers between 10 and 50
odd_numbers = [n for n in range(10, 51) if n % 2 != 0]
# First 10 odd numbers
first_10_odds = odd_numbers[:10]
print(first_10_odds)

# 5. write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
# Take input from user
num = int(input("Enter a number: "))
# Print multiplication table
print(f"\nMultiplication Table of {num}")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 6. write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
# Initialize counter
count = 0

print("Even numbers between 1 and 50:")

# Loop through numbers 1 to 50
for i in range(1, 51):
    if i % 2 == 0:   # check if even
        print(i, end=" ")
        count += 1

print("\n\nTotal even numbers between 1 and 50:", count)


# 7. ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.
ls1 = [("Jay", '20'), ("Mo", '30'), ("Mya", '32')]

# Calculate total quantity
total = sum(int(qty) for _, qty in ls1)
print("Total quantity:", total)
