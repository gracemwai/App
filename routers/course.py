from fastapi import APIRouter,HTTPException
from schemas.course import Course 
from repositories.course import(
    add_course,
    get_courses,
    update_course,
    get_course_by_id,
    delete_course
)
router=APIRouter(prefix="/courses",tags=["courses"])
@router.get("")
def list_courses():
    courses=get_courses()
    return courses



@router.post("")
def register_courses(course:Course):
    add_course(course.title,course.course_code,course.department,course.max_capacity)
    return {"message": "course registered","course":course}
@router.get("courses/{id}")
def course_detail(id:int):
    course= get_course_by_id(id)
    return course
@router.put("/courses/{id}")
def edit_course(id: int, course: Course):
   existing_course = get_course_by_id(id)
   if not existing_course:
       raise HTTPException(status_code=404, detail="Course not found")
   update_course(id, course.title, course.course_code, course.department, course.max_capacity)
   return {"message": "course updated", "course": course}
@router.delete("/courses/{id}")
def remove_course(id:int):
    existing_course = get_course_by_id(id)
    if not existing_course:
      raise HTTPException(status_code=404, detail="Course not found")  
    delete_course(id)
    return {"message": f"course with id {id} deleted successfully"}