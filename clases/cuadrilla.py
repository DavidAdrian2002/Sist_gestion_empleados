class Cuadrilla:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre, zona_id=None):
        query = "INSERT INTO cuadrilla (nombre, zona_id) VALUES (%s, %s)"
        cursor = self.db.execute(query, (nombre, zona_id))
        return cursor.lastrowid if cursor else None

    def leer(self, cuadrilla_id):
        cursor = self.db.execute("SELECT * FROM cuadrilla WHERE id = %s", (cuadrilla_id,))
        return cursor.fetchone() if cursor else None

    def actualizar(self, cuadrilla_id, **kwargs):
        campos = []
        valores = []
        for key, value in kwargs.items():
            campos.append(f"{key} = %s")
            valores.append(value)
        valores.append(cuadrilla_id)
        query = f"UPDATE cuadrilla SET {', '.join(campos)} WHERE id = %s"
        cursor = self.db.execute(query, tuple(valores))
        return bool(cursor)

    def eliminar(self, cuadrilla_id):
        cursor = self.db.execute("DELETE FROM cuadrilla WHERE id = %s", (cuadrilla_id,))
        return bool(cursor)

    def listar(self):
        cursor = self.db.execute("SELECT * FROM cuadrilla")
        return cursor.fetchall() if cursor else []
