from collections import namedtuple
Student = namedtuple("Student", ["name","marks"])
s1 = Student("Arun", 90)
print(s1.name)
print(s1.marks)