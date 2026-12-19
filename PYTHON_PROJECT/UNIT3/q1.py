
# Name:
# Roll No:
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):

        super().__init__(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 hourly_rate, hours):

        super().__init__(emp_id, name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


# Creating employee objects
employees = [
    FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Aman", "HR", 200, 50),
    Intern(103, "Priya", "Sales", 10000, 0.9)
]

print("===== MONTHLY PAYROLL REPORT =====")

total = 0

for emp in employees:
    print("\n---------------------")
    emp.display_info()
    total += emp.calculate_salary()

print("\nTotal Monthly Expenditure:", total)
