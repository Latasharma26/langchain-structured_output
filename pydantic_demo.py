from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):
    # name:str='nitish' // default value  
    name: str
    age: Optional[int] = None # optional field
    email: EmailStr
    # cgpa: float = Field( ge=0.0, le=10.0 ) # field with validation
    cgpa: float = Field( ge=0.0, le=10.0 , default=5) # field with validation

 
# new_student = {"name": "nitish","email":"abc" } // will give error as abc is not valid email
# new_student = {"name": "nitish","email":"abc@gmail.com","cgpa":9 } 
new_student = {"name": "nitish","email":"abc@gmail.com" }


student = Student(**new_student)
print(student)
print(type(student))
student_dict = dict(student) # to convert pydantic model to dictionary
print(student_dict['age'])
student_json = student.model_dump_json() # to convert pydantic model to json
print(student_json)

