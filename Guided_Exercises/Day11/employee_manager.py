class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

emp = Employee("Arun", 30000)

mgr = Manager("Priya", 50000, "IT")

print(emp.name, emp.salary)
print(mgr.name, mgr.salary, mgr.department)

class Engineer(Employee):
    def calculate_salary(self):
        return self.salary + 5000


class Intern(Employee):
    def calculate_salary(self):
        return self.salary + 1000


engineer = Engineer("Arun", 30000)
intern = Intern("Priya", 10000)

print("Engineer salary:", engineer.calculate_salary())
print("Intern salary:", intern.calculate_salary())

class ReportMixin:
    def generate_report(self):
        return self.name + " report generated"


class Consultant(Engineer, ReportMixin):
    pass


consultant = Consultant("Kumar", 40000)

print(consultant.calculate_salary())
print(consultant.generate_report())

print(Consultant.__mro__)

def payroll(employee):
    print(employee.name, "Salary:", employee.calculate_salary())


print("\n--- Payroll ---")

payroll(engineer)
payroll(intern)
payroll(consultant)