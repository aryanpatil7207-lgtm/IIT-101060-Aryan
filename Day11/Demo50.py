
# Inheritance represents is-a relation between classes.
#   Parent is-a Child e.g. Employee is-a Person
#   Parent class members are available & reused in Child class.
#   Parent class is generalized, while child class is specialized.
# Python syntax for inheritance:
#   class Child(Parent):
#       ...

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Person: name={self.name}, age={self.age}")

class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary

    def display(self):
        super().display()
        print(f"Employee: salary: {self.salary}")

p1 = Person("Steve", 56)
p1.display()
e1 = Employee("John", 45, 55000)
e1.display()