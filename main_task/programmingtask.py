#Create a class called Payroll whose major task is to calculate an individual’s Net Salary by getting the inputs basic salary and benefits. Create 5 different class methods which will calculate the payee, 
#nhif_deductions, nhdf_deductions, nssf_deductions, gross_salary and net_salary
class Payroll:
    def __init__(self, basic_salary, benefits):
        self.basic_salary = basic_salary
        self.benefits = benefits
        self.gross = self.gross_salary()

    # 1. Gross Salary
    def gross_salary(self):
        return self.basic_salary + self.benefits

    # 2. NHIF Deductions
    def nhif_deductions(self):
        gross = self.gross
        if gross <= 5999:
            return 150
        elif gross <= 7999:
            return 300
        elif gross <= 11999:
            return 400
        elif gross <= 14999:
            return 500
        elif gross <= 19999:
            return 600
        elif gross <= 24999:
            return 750
        elif gross <= 29999:
            return 850
        elif gross <= 34999:
            return 900
        elif gross <= 39999:
            return 950
        elif gross <= 44999:
            return 1000
        elif gross <= 49999:
            return 1100
        elif gross <= 59999:
            return 1200
        elif gross <= 69999:
            return 1300
        elif gross <= 79999:
            return 1400
        elif gross <= 89999:
            return 1500
        elif gross <= 99999:
            return 1600
        else:
            return 1700

    # 3. NSSF Deductions (6% capped at 18000)
    def nssf_deductions(self):
        nssf_gross = min(self.gross, 18000)
        return nssf_gross * 0.06

    # 4. NHDF Deductions (1.5% of gross)
    def nhdf_deductions(self):
        return self.gross * 0.015

    # 5. PAYE calculation
    def payee(self):
        taxable_income = self.gross - (
            self.nhif_deductions() + self.nssf_deductions() + self.nhdf_deductions()
        )
        if taxable_income <= 24000:
            return taxable_income * 0.10
        elif taxable_income <= 32333:
            return (24000 * 0.10) + ((taxable_income - 24000) * 0.25)
        elif taxable_income <= 500000:
            return (24000 * 0.10) + (8333 * 0.25) + ((taxable_income - 32333) * 0.30)
        elif taxable_income <= 800000:
            return (24000 * 0.10) + (8333 * 0.25) + ((500000 - 32333) * 0.30) + (
                (taxable_income - 500000) * 0.325
            )
        else:
            return (24000 * 0.10) + (8333 * 0.25) + ((500000 - 32333) * 0.30) + (
                300000 * 0.325
            ) + ((taxable_income - 800000) * 0.35)

    # 6. Net Salary
    def net_salary(self):
        return self.gross - (
            self.nhif_deductions()
            + self.nssf_deductions()
            + self.nhdf_deductions()
            + self.payee()
        )


# --------------------------
# Example usage
# --------------------------
basic = float(input("Enter basic salary: "))
benefits = float(input("Enter benefits: "))

employee = Payroll(basic, benefits)

print("\n--- PAYROLL SUMMARY ---")
print("Gross Salary:", employee.gross_salary())
print("NHIF Deduction:", employee.nhif_deductions())
print("NSSF Deduction:", employee.nssf_deductions())
print("NHDF Deduction:", employee.nhdf_deductions())
print("PAYE Deduction:", employee.payee())
print("Net Salary:", employee.net_salary())
