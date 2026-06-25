from database import create_table,add_student,get_students,update_student,delete_student
from database import create_table,add_teacher,get_teachers,update_teacher,delete_teacher
from database import create_table,add_course,get_courses,update_course,delete_course
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()


@app.get("/")
def home():
    return {"message":"Welcome to my API server"}


@app.get("/students")
def list_students():
    students=get_students()
    #students=[ {"name":"Najma","age":23,"country":"Ethiopia"}, {"name":"Grace","age":24,"country":"Kenya"}, {"name":"Mwakida","age":32,"country":"Kenya"}]
    return students

class Student(BaseModel):
    name:str
    age:int
    email:str
    id_number:int

@app.post("/students")
def register_students(student:Student):
    add_student(student.name,student.age,student.email,student.id_number)
    return {"message":"student registered","student":student}

@app.get("students/{id}")
def student_detail(id:int):
    student=get_student(id)
    return student
@app.put("/students/{id}")
def edit_student(id: int, student: Student):
    existing_student = get_student_by_id(id)
    if not existing_student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    update_student(id, student.name, student.age, student.email, student.id_number)
    return {"message": "student updated", "student": student}
@app.delete("/students/{id}")
def remove_student(id: int):
    existing_student = get_student_by_id(id)
    if not existing_student:
        raise HTTPException(status_code=404, detail="Student not found")
        
    delete_student(id)
    return {"message": f"student with id {id} deleted successfully"}





@app.get("/teachers")
def list_teachers():
    teachers=get_teachers()
    return teachers


class Teacher(BaseModel):
    name:str
    subject:str
    email:str
    employee_id:int

@app.post("/teachers")
def register_teachers(teacher:Teacher):
    add_teacher(teacher.name,teacher.subject,teacher.email,teacher.employee_id)
    return {"message":"teacher registered","teacher":teacher}
@app.get("teachers/{id}")
def teacher_detail(id:int):
    teacher=get_teacher(id)
    return teacher
@app.put("/teachers/{id}")
def edit_teacher(id: int, teacher: Teacher):
    existing_teacher = get_teacher_by_id(id)
    if not existing_teacher:
        raise {"message":"Teacher not found"} 
    
    update_teacher(id, teacher.name, teacher.subject, teacher.email, teacher.employee_id)
    return {"message": "teacher updated", "teacher": teacher}
@app.delete("/teachers/{id}")
def remove_teacher(id: int):
    existing_teacher = get_teacher_by_id(id)
    if not existing_teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
        
    delete_teacher(id)
    return {"message": f"teacher with id {id} deleted successfully"}



@app.get("/courses")
def list_courses():
    courses=get_courses()
    return courses

class Course(BaseModel):
    title:str
    course_code:int
    department:str
    max_capacity:int

@app.post("/courses")
def register_courses(course:Course):
    add_course(course.title,course.course_code,course.department,course.max_capacity)
    return {"message": "course registered","course":course}
@app.get("courses/{id}")
def course_detail(id:int):
    course=get_course(id)
    return course
@app.put("/courses/{id}")
def edit_course(id: int, course: Course):
   existing_course = get_course_by_id(id)
   if not existing_course:
       raise HTTPException(status_code=404, detail="Course not found")
   update_course(id, course.title, course.course_code, course.department, course.max_capacity)
   return {"message": "course updated", "course": course}
@app.delete("/courses/{id}")
def remove_course(id:int):
    existing_course = get_course_by_id(id)
    if not existing_course:
      raise HTTPException(status_code=404, detail="Course not found")  
    delete_course(id)
    return {"message": f"course with id {id} deleted successfully"}





