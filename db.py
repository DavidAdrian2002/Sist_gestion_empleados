import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self, host='localhost', user='root', password='', database='gestion_empleados'):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user="root",
                password="tecnica2019",
                database="gestion_empleados",
            )
            self.cursor = self.conn.cursor(dictionary=True)
            print("Conexión a la base de datos exitosa.")
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            self.conn = None
            self.cursor = None

    def execute(self, query, params=None):
        try:
            self.cursor.execute(query, params or ())
            self.conn.commit()
            return self.cursor
        except Error as e:
            print(f"Error en la consulta: {e}")
            return None

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
