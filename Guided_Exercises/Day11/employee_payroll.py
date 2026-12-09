
# Base Employee class

class Employee:

    def __init__(self, name, employee_id, basic_salary):
        self.name = name
        self.employee_id = employee_id
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


# Task 1: Manager inherits Employee

class Manager(Employee):

    def __init__(self, name, employee_id, basic_salary, team_size):

        super().__init__(name, employee_id, basic_salary)

        self.team_size = team_size

    def calculate_salary(self):
        bonus = self.team_size * 1000
        return self.basic_salary + bonus


# Task 2: Engineer overrides salary calculation

class Engineer(Employee):

    def calculate_salary(self):
        allowance = 5000
        return self.basic_salary + allowance


# Task 2: Intern overrides salary calculation

class Intern(Employee):

    def calculate_salary(self):
        stipend = 10000
        return stipend


# Task 3: Mixin class

class ConsultantMixin:

    def calculate_project_fee(self):
        return 8000


# Consultant inherits Engineer and ConsultantMixin

class Consultant(Engineer, ConsultantMixin):

    def calculate_salary(self):
        salary = super().calculate_salary()
        project_fee = self.calculate_project_fee()

        return salary + project_fee


# Task 4: Payroll function

def generate_payroll(employee):

    print("\nEmployee Name:", employee.name)
    print("Employee ID:", employee.employee_id)
    print("Salary:", employee.calculate_salary())


# Create employee objects

employee1 = Employee("Arun", 101, 20000)

manager1 = Manager("Priya", 102, 40000, 5)

engineer1 = Engineer("Kumar", 103, 30000)

intern1 = Intern("Divya", 104, 5000)

consultant1 = Consultant("Ravi", 105, 50000)


# Generate payroll for all employees

print("===== EMPLOYEE PAYROLL =====")

generate_payroll(employee1)

generate_payroll(manager1)

generate_payroll(engineer1)

generate_payroll(intern1)

generate_payroll(consultant1)


# Display Method Resolution Order

print("\n===== CONSULTANT MRO =====")

print(Consultant.__mro__)
