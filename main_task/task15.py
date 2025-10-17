#Write a program that takes input of someone's basic salary and benefits, adds them to find the gross salary then 
# uses  the gross salary to find the NHIF. 
# Input basic salary and benefits
basic = float(input("Enter basic salary: "))
benefits = float(input("Enter benefits: "))

# Calculate gross salary
gross = basic + benefits
print("Gross Salary:", gross)

# NHIF rates in Kenya (as of current standard rates)
if gross <= 5999:
    nhif = 150
elif gross <= 7999:
    nhif = 300
elif gross <= 11999:
    nhif = 400
elif gross <= 14999:
    nhif = 500
elif gross <= 19999:
    nhif = 600
elif gross <= 24999:
    nhif = 750
elif gross <= 29999:
    nhif = 850
elif gross <= 34999:
    nhif = 900
elif gross <= 39999:
    nhif = 950
elif gross <= 44999:
    nhif = 1000
elif gross <= 49999:
    nhif = 1100
elif gross <= 59999:
    nhif = 1200
elif gross <= 69999:
    nhif = 1300
elif gross <= 79999:
    nhif = 1400
elif gross <= 89999:
    nhif = 1500
elif gross <= 99999:
    nhif = 1600
else:
    nhif = 1700

print("NHIF Deduction:", nhif)