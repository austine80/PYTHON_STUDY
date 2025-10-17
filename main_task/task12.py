#Write a program that prints the largest of 4 inputs taken as input from a user.
nums = []
for i in range(4):
    n = int(input(f"Enter number {i+1}: "))
    nums.append(n)

print("Largest number is:", max(nums))