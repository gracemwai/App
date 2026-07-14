from database import get_connector

def add_teacher(name,subject,email,employee_id):
    with get_connector() as connection:
        connection.execute(
            'INSERT INTO teachers (name,subject,email,employee_id) VALUES (?,?,?,?)',
            (name,subject,email,employee_id),
        )
def get_teachers():
    with get_connector() as connection:
        return connection.execute('SELECT * FROM teachers').fetchall()
    
def get_teacher_by_id(teacher_id):
    with get_connector() as connection:
        return connection.execute( 'SELECT * FROM teachers WHERE id=?', (teacher_id)).fetchone()

def update_teacher(teacher_id,name,subject,email,employee_id):
    with get_connector() as connection:
        connection.execute(
            '''UPDATE teachers 
               SET name= ?,subject=?, email= ?,employee_id= ?
               WHERE id= ?''',
            (name, subject, email, employee_id, teacher_id)

        )
def delete_teacher(teacher_id):
    with get_connector() as connection:
        connection.execute('DELETE FROM teachers WHERE id = ?', (teacher_id,))