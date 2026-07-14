from database import get_connector

def create_table():
    with get_connector() as connection:
        connection.execute('''CREATE TABLE IF NOT EXIST students(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           email TEXT NOT NULL,
                           id_number INTEGER NOT NULL
                           )''')