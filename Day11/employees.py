class Employee:

    def __init__(self, name, employee_id, basic_salary):
        self.name = name
        self.employee_id = employee_id
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


class Manager(Employee):

    def __init__(self, name, employee_id, basic_salary, bonus):
        super().__init__(name, employee_id, basic_salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.basic_salary + self.bonus


class Engineer(Employee):

    def __init__(self, name, employee_id, basic_salary, allowance):
        super().__init__(name, employee_id, basic_salary)
        self.allowance = allowance

    def calculate_salary(self):
        return self.basic_salary + self.allowance


class Intern(Employee):

    def __init__(self, name, employee_id, basic_salary, stipend):
        super().__init__(name, employee_id, basic_salary)
        self.stipend = stipend

    def calculate_salary(self):
        return self.basic_salary + self.stipend


# Mixin class
class ProjectMixin:

    def project_details(self):
        return "Working on Python Development Project"


# Consultant inherits from Engineer and ProjectMixin
class Consultant(Engineer, ProjectMixin):

    def __init__(self, name, employee_id, basic_salary, allowance, consultancy_fee):
        super().__init__(name, employee_id, basic_salary, allowance)
        self.consultancy_fee = consultancy_fee

    def calculate_salary(self):
        return super().calculate_salary() + self.consultancy_fee