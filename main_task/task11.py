#Write a program that takes the date of birth of a person and the program outputs the age in terms of years,months,days TODAY.
from datetime import date

# Input date of birth
dob_input = input("Enter your date of birth (YYYY-MM-DD): ")
dob = date.fromisoformat(dob_input)

# Today's date
today = date.today()

# Calculate difference
years = today.year - dob.year
months = today.month - dob.month
days = today.day - dob.day

# Adjust if needed (negative months/days)
if days < 0:
    months -= 1
    # borrow days from previous month
    prev_month = (today.month - 1) or 12
    prev_year = today.year if today.month != 1 else today.year - 1
    days_in_prev_month = (date(prev_year, prev_month % 12 + 1, 1) - date(prev_year, prev_month, 1)).days
    days += days_in_prev_month

if months < 0:
    years -= 1
    months += 12

print(f"Age: {years} years, {months} months, {days} days")