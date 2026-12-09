from employees import Employee, Manager, Engineer, Intern, Consultant


def payroll(employee):
    print("Employee Name:", employee.name)
    print("Employee ID:", employee.employee_id)
    print("Salary:", employee.calculate_salary())
    print("------------------------")


# Create employee objects
employee1 = Employee("Arun", 101, 20000)

manager1 = Manager("Bala", 102, 50000, 10000)

engineer1 = Engineer("Kumar", 103, 30000, 5000)

intern1 = Intern("Ravi", 104, 10000, 2000)

consultant1 = Consultant("Priya", 105, 40000, 5000, 10000)


# Payroll processing
employees = [
    employee1,
    manager1,
    engineer1,
    intern1,
    consultant1
]

print("===== EMPLOYEE PAYROLL =====")

for employee in employees:
    payroll(employee)


# MRO demonstration
print("\n===== CONSULTANT MRO =====")

print(Consultant.__mro__)


# Mixin method
print("\nProject Details:")
print(consultant1.project_details())