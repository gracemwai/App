from database import get_connector

def create_table():
    with get_connector() as connection:
        connection.execute('''CREATE TABLE IF NOT EXIST teachers(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           subject TEXT NOT NULL,
                           email TEXT NOT NULL,
                           employee_id INTEGER NOT NULL
                           )''')