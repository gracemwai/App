from fastapi import APIRouter,HTTPException
from schemas.teacher import Teacher
from repositories.teacher import(
    add_teacher,
    get_teachers,
    update_teacher,
    get_teacher_by_id,
    delete_teacher
)
router=APIRouter(prefix="/teachers",tags=["teachers"])

@router.get("")
def list_teachers():
    teachers=get_teachers()
    return teachers

@router.post("")
def register_teachers(teacher:Teacher):
    add_teacher(teacher.name,teacher.subject,teacher.email,teacher.employee_id)
    return {"message":"teacher registered","teacher":teacher}
@router.get("teachers/{id}")
def teacher_detail(id:int):
    teacher=get_teacher_by_id(id)
    return teacher
@router.put("/teachers/{id}")
def edit_teacher(id: int, teacher: Teacher):
    existing_teacher = get_teacher_by_id(id)
    if not existing_teacher:
        raise {"message":"Teacher not found"} 
    
    update_teacher(id, teacher.name, teacher.subject, teacher.email, teacher.employee_id)
    return {"message": "teacher updated", "teacher": teacher}
@router.delete("/teachers/{id}")
def remove_teacher(id: int):
    existing_teacher = get_teacher_by_id(id)
    if not existing_teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
        
    delete_teacher(id)
    return {"message": f"teacher with id {id} deleted successfully"}