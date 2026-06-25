import sqlite3
from contextlib import contextmanager

sqlite3_file_name="school.db"
@contextmanager
def get_connector():
    connection=sqlite3.connect(sqlite3_file_name)
    connection.row_factory=sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()

def create_table():
    with get_connector as connection:
        connection.execute('''CREATE TABLE IF NOT EXIST students(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           email TEXT NOT NULL,
                           id_number INTEGER NOT NULL
                           )''')
        
def add_student(name,age,email,id_number):
    with get_connector() as connection:
        connection.execute(
            'INSERT INTO students (name,age,email,id_number) VALUES (?,?,?,?)',
            (name,age,email,id_number),
        )

def get_students():
    with get_connector as connection:
        return connection.execute('SELECT * FROM students').fetchall()
    
def get_students(student_id):
    with get_connector as connection:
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

def create_table():
    with get_connector as connection:
        connection.execute('''CREATE TABLE IF NOT EXIST teachers(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           subject TEXT NOT NULL,
                           email TEXT NOT NULL,
                           employee_id INTEGER NOT NULL
                           )''')
def add_teacher(name,subject,email,employee_id):
    with get_connector() as connection:
        connection.execute(
            'INSERT INTO teachers (name,subject,email,employee_id) VALUES (?,?,?,?)',
            (name,subject,email,employee_id),
        )
def get_teachers():
    with get_connector as connection:
        return connection.execute('SELECT * FROM teachers').fetchall()
    
def get_teacher_by_id(teacher_id):
    with get_connector as connection:
        return connection.execute( 'SELECT * FROM teachers WHERE id=?', (teacher_id)).fetchone()

def update_teacher(teacher_id,name,subject,email,employee_id):
    with get_connector as connection:
        connection.execute(
            '''UPDATE teachers 
               SET name= ?,subject=?, email= ?,employee_id= ?
               WHERE id= ?''',
            (name, subject, email, employee_id, teacher_id)

        )
def delete_teacher(teacher_id):
    with get_connector as connection:
        connection.execute('DELETE FROM teachers WHERE id = ?', (teacher_id,))



def create_table():
    with get_connector as connection:
        connection.execute('''CREATE TABLE IF NOT EXIST courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           title TEXT NOT NULL,
                           course_code TEXT NOT NULL UNIQUE,
                           department TEXT NOT NULL,
                           max_capacity INTEGER NOT NULL
                           )''')
def add_course(title,course_code,department,max_capacity):
    with get_connector as connection:
        connection.execute(
            'INSERT INTO courses (title,course_code,department,max_capacity) VALUES (?,?,?,?)',
            (title,course_code,department,max_capacity),
        )
def get_courses():
    with get_connector as connection:
        return connection.execute('SELECT * FROM courses').fetchall()
    
def get_course_by_id(course_id):
    with get_connector as connection:
        return connection.execute('SELECT * FROM courses WHERE id=?',(course_id)).fetchone()

def update_course(course_id,title,course_code,department,max_capacity):
    with get_connector as connection:
        connection.execute(
            '''UPDATE courses 
            SET title= ?,course_code=?,department=?,max_capacity=?
            WHERE id=?'''
          (title, course_code, department, max_capacity, course_id)  
        )
def delete_course(course_id):
    with get_connector as connection:
        connection.execute('DELETE FROM courses WHERE id= ?',(course_id))