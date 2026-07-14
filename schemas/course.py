from pydantic import BaseModel
class Course(BaseModel):
    title:str
    course_code:int
    department:str
    max_capacity:int