from pydantic import BaseModel

class Person(BaseModel):
    id: int
    name: str
    age: int

p1 = Person(id=7, name="James Bond", age=65)
print("p1 =>", p1)
p2 = Person(id=10, name="Sachin Tendulkar", age=56) 
print("p2 =>", p2)