from database import get_connector

def add_student(name,age,email,id_number):
    with get_connector() as connection:
        connection.execute(
            'INSERT INTO students (name,age,email,id_number) VALUES (?,?,?,?)',
            (name,age,email,id_number),
        )

def get_students():
    with get_connector() as connection:
        return connection.execute('SELECT * FROM students').fetchall()
    
def get_student(student_id):
    with get_connector() as connection:
        return connection.excute('SELECT * FROM students WHERE id=?', (student_id)).fetchone()
    
def update_student(student_id, name, age, email, id_number):
     with get_connector() as connection:
        connection.execute('''UPDATE students 
               SET name = ?, age = ?, email = ?, id_number = ? 
               WHERE id = ?''',
            (name, age, email, id_number, student_id)
        )
def delete_student(student_id):
    with get_connector() as connection:
        connection.execute('DELETE FROM students WHERE id = ?', (student_id,))