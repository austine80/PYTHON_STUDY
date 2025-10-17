class person:
    def __init__(self, name):
        self.name = name


obj1 = person("Alvin")
print(obj1.name)


class HP:
    def __init__(self):
        self.logo = "HP"


elitebook = HP()
envy = HP()

print(envy.logo)
print(elitebook.logo)


class Bankaccount:
    def __init__(self, account_number, balance, owner_name):
        self.account_number = account_number
        self.balance = balance
        self.owner_name = owner_name

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(
                f"{self.owner_name} deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print(
                f"Insufficient funds {self.owner_name} has only {self.balance}")
        else:
            self.balance -= amount
            print(f"{self.owner_name} withdrew {amount}. New balance: {self.balance}")

    def display_info(self):
        print(f"Owner: {self.owner_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: {self.balance}")


# Create two bank accounts
account1 = Bankaccount("001", 5000, "Mary")
account2 = Bankaccount("002", 3000, "Robert")

# Perform transactions
account1.deposit(2000)
account1.withdraw(1000)
account1.display_info()

account2.deposit(1500)
account2.withdraw(4000)
account2.display_info()


# Create a student class
# It should have the following attributes
# student_id, name, email, course
# it should have the following methods
# enrol_course()
# drop_course()
# set_grade()
# display_info()
# create 2 student objects who can do all of the above.
class Student:
    def __init__(self, student_id, name, email, course, grade):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.course = course
        self.grade = grade

    def enrol_course(self, course):
        self.course = course
        print(f"{self.name} enrolled in {course}")

    def drop_course(self):
        if self.course:
            print(f"{self.name} dropped {self.course}")

        else:
            print(f"{self.name} is not enrolled in any course")

    def set_grade(self, grade):
        if self.course:
            self.grade = grade
            print(f"Grade for {self.name} in {self.course} set to {grade}")
        else:
            print(f"{self.name} is not enrolled in any course")

    def display_info(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


student1 = Student(101, "mike", "mike@gmail.com")
student2 = Student(102, "john", "john@gmail.com")

student1.enrol_course("Mathematics")
student1.set_grade("A")

student2.enrol_course("Physics")
student2.set_grade("B+")

student1.display_info()
student2.display_info()

# Create a car class
# Have the following attributes; brand, model,year, fuel_capacity, fuel_level, is_runing (boolean value)
# Have the methods
# start()
# stop()
# refuel()
# drive()
# display_car_info()


class Car:
    # constructor creating and initializing the attributes
    def __init__(self, brand, model, year, fuel_capacity):
        self.brand = brand
        self.model = model
        self.year = year
        self.fuel_capacity = fuel_capacity
        self.fuel_level = 0
        self.is_runing = False

    def start(self):  # behaviour
        if self.fuel_level > 0:
            self.is_runing = True
            print("Car started.")
        else:
            print("No fuel! Please refuel first.")

    def stop(self):
        self.is_runing = False
        print("Car stopped.")

    def refuel(self, amount):
        self.fuel_level += amount
        if self.fuel_level > self.fuel_capacity:
            self.fuel_level = self.fuel_capacity
        print(f"Refueled. Current fuel: {self.fuel_level}")

    def drive(self):
        if self.is_runing and self.fuel_level > 0:
            self.fuel_level -= 1   # use 1 liter each drive
            print("Car is driving...")
        else:
            print("Cannot drive. Either car is off or no fuel.")

    def display_car_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)
        print("Fuel:", self.fuel_level, "/", self.fuel_capacity)
        print("Running:", self.is_runing)


# Example use
car1 = Car("Mazda", "Demio", 2024, 50)
car1.display_car_info()
car1.start()
car1.refuel(10)
car1.start()
car1.drive()
car1.display_car_info()
car1.stop()
