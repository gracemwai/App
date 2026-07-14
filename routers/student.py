from fastapi import APIRouter, HTTPException
from schemas.student import Student
from repositories.student import(
    add_student,
    get_students,
    update_student,
    delete_student,
    get_student

)
router=APIRouter(prefix="/students",tags=["students"])

@router.get("")
def list_students():
    return get_students()
    #students=[ {"name":"Najma","age":23,"country":"Ethiopia"}, {"name":"Grace","age":24,"country":"Kenya"}, {"name":"Mwakida","age":32,"country":"Kenya"}]

@router.post("")
def register_students(student:Student):
    add_student(student.name,student.age,student.email,student.id_number)
    return {"message":"student registered","student":student}

@router.get("students/{id}")
def student_detail(id:int):
    student=get_student(id)
    return student
@router.put("/students/{id}")
def edit_student(id: int, student: Student):
    existing_student = get_student(id)
    if not existing_student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    update_student(id, student.name, student.age, student.email, student.id_number)
    return {"message": "student updated", "student": student}
@router.delete("/students/{id}")
def remove_student(id: int):
    existing_student = get_student(id)
    if not existing_student:
        raise HTTPException(status_code=404, detail="Student not found")
        
    delete_student(id)
    return {"message": f"student with id {id} deleted successfully"}
