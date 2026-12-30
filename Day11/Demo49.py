
# class: user defined data type 
#   = collection of data members (fields) and member functions (methods)
# object: instance of the class
#   = gets memory, stores state (values of fields)

# empty function
#   pass - indicate that further statements are not part of the function
def func():
    pass

# --------------------------------------------------------

# empty class
#   pass - indicate that further statements are not part of the class
class Test:
    pass

# t1, t2 are objects of Test class
t1 = Test()
print("t1:", t1, " -- type:", type(t1))
t2 = Test()
print("t2:", t2, " -- type:", type(t2))

# --------------------------------------------------------

# constructor is special member fn of the class.
#   - its purpose is to initialize object fields
#   - in Python class, constructors are written as special method __init__()
# each class method has first special argument i.e. "self"
#   - self = address/reference of current object (same as this pointer in java/c++)
#   - self is explicit arg in fn defn. it is auto-passed.

class Product:
    # constructor/initializer
    def __init__(self):
        # self.field = value <-- auto creates a field in current object.
        self.id = 1
        self.name = "iMac"
        self.price = 250000
        self.__desc = "Costly Computer" # private field (cannot be accessed outside class)

    # method
    def display(self):
        print(f"Product: Id: {self.id}, Name: {self.name}, Price: {self.price}")

p1 = Product()
p1.display()
print("Product Name:", p1.name)
# print("Product Desc:", p1.__desc) # error: cannot access private fields
# --------------------------------------------------------

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Person: name={self.name}, age={self.age}")

    def can_vote(self):
        return self.age >= 18

p1 = Person("aryan", 21)
print("p1:", p1)
p1.display()
print("p1 can vote:", p1.can_vote())

p2 = Person("Sakshi", 13)
print("p2:", p2)
p2.display()
print("p2 can vote:", p2.can_vote())