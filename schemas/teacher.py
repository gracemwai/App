from pydantic import BaseModel
class Teacher(BaseModel):
    name:str
    subject:str
    email:str
    employee_id:int