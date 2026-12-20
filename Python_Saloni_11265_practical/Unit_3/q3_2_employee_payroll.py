# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Employee':<12}{self.calculate_salary():>10.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_percent, da_percent, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * hra_percent / 100
        self.da = base_salary * da_percent / 100
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Full-Time':<12}{self.calculate_salary():>10.2f}")


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Part-Time':<12}{self.calculate_salary():>10.2f}")


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        # stipend is reduced according to attendance
        return self.base_salary * self.attendance_percent / 100

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Intern':<12}{self.calculate_salary():>10.2f}")


# list of mixed objects
employees = [
    FullTimeEmployee(101, "Ramesh", "Computer", 50000, 20, 10, 5000),
    FullTimeEmployee(102, "Sunita", "Maths", 45000, 20, 10, 4000),
    PartTimeEmployee(201, "Amit", "Physics", 500, 80),
    PartTimeEmployee(202, "Neha", "English", 450, 60),
    Intern(301, "Rohan", "Computer", 10000, 90),
    Intern(302, "Priya", "Library", 8000, 75),
]

print("========== MONTHLY PAYROLL REPORT ==========")
print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<12}{'Salary':>10}")
print("-" * 52)

total_expense = 0
for emp in employees:
    emp.display_info()                  # polymorphism: different class, same method call
    total_expense += emp.calculate_salary()

print("-" * 52)
print(f"{'Total expenditure':<42}{total_expense:>10.2f}")
