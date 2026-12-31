
from pydantic import BaseModel, Field
from typing import Any

class Student(BaseModel):
    roll: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=40)
    marks: int | float = Field(ge=0, le=100)
    subjects: list[str] = Field(min_length=1)
    description: Any = "no description"

s1 = Student(roll=123, name="Nilesh", marks=76, subjects=["genai", "mern"])
print("s1 =>", s1)
s2 = Student(roll=234, name="Nitin", marks=87.3, subjects=["hr"])
print("s2 =>", s2)
s3 = Student(roll=-3, name="Manisha", marks=198.4, subjects=[]) # Error
print("s3 =>", s3)