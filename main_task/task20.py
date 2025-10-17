#Continue with the same program and calculate an individual’s Net Salary using:
# net_salary = gross_salary - (nhif + nhdf +  nssf + payee)

# Input basic salary and benefits
basic = float(input("Enter basic salary: "))
benefits = float(input("Enter benefits: "))

# Calculate gross salary
gross = basic + benefits
print("Gross Salary:", gross)

# NHIF rates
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

# NSSF calculation (6% of gross, max gross = 18000)
nssf_gross = min(gross, 18000)   # cap at 18000
nssf = nssf_gross * 0.06
print("NSSF Deduction:", nssf)

# NHDF calculation (1.5% of gross salary)
nhdf = gross * 0.015
print("NHDF Deduction:", nhdf)

# Taxable Income
taxable_income = gross - (nssf + nhdf + nhif)
print("Taxable Income:", taxable_income)

# PAYE calculation
if taxable_income <= 24000:
    paye = taxable_income * 0.10
elif taxable_income <= 32333:
    paye = (24000 * 0.10) + ((taxable_income - 24000) * 0.25)
elif taxable_income <= 500000:
    paye = (24000 * 0.10) + (8333 * 0.25) + ((taxable_income - 32333) * 0.30)
elif taxable_income <= 800000:
    paye = (24000 * 0.10) + (8333 * 0.25) + ((500000 - 32333) * 0.30) + ((taxable_income - 500000) * 0.325)
else:
    paye = (24000 * 0.10) + (8333 * 0.25) + ((500000 - 32333) * 0.30) + (300000 * 0.325) + ((taxable_income - 800000) * 0.35)

print("PAYE Deduction:", paye)

# Net Salary
net_salary = gross - (nhif + nssf + nhdf + paye)
print("Net Salary:", net_salary)
