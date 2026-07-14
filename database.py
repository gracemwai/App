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
