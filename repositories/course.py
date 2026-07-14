from database import get_connector

def add_course(title,course_code,department,max_capacity):
    with get_connector as connection:
        connection.execute(
            'INSERT INTO courses (title,course_code,department,max_capacity) VALUES (?,?,?,?)',
            (title,course_code,department,max_capacity),
        )
def get_courses():
    with get_connector() as connection:
        return connection.execute('SELECT * FROM courses').fetchall()
    
def get_course_by_id(course_id):
    with get_connector() as connection:
        return connection.execute('SELECT * FROM courses WHERE id=?',(course_id)).fetchone()

def update_course(course_id,title,course_code,department,max_capacity):
    with get_connector() as connection:
        cursor = connection.cursor
        connection.execute(
            '''UPDATE courses 
            SET title= ?,course_code=?,department=?,max_capacity=?
            WHERE id=?'''
          (title, course_code, department, max_capacity, course_id)  
        )
        box= cursor.execute('SELECT * FROM courses WHERE id=?',(id)).fetchone()
        return dict(box) if box else None
    
def delete_course(course_id):
    with get_connector() as connection:
        connection.execute('DELETE FROM courses WHERE id= ?',(course_id))