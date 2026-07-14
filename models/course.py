from database import get_connector

def create_table():
    with get_connector() as connection:
        connection.execute('''CREATE TABLE IF NOT EXIST courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           title TEXT NOT NULL,
                           course_code TEXT NOT NULL UNIQUE,
                           department TEXT NOT NULL,
                           max_capacity INTEGER NOT NULL
                           )''')