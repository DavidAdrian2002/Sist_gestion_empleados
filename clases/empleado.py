class Empleado:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre, dni, puesto_id, cuadrilla_id, es_jefe=False, cobertura_id=None,
               telefono=None, provincia=None, localidad=None, direccion=None, nacionalidad=None):
        query = """
        INSERT INTO empleado 
            (nombre, dni, puesto_id, cuadrilla_id, es_jefe, cobertura_id,
             telefono, provincia, localidad, direccion, nacionalidad)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            nombre, dni, puesto_id, cuadrilla_id, es_jefe, cobertura_id,
            telefono, provincia, localidad, direccion, nacionalidad
        )

        cursor = self.db.conn.cursor()
        try:
            cursor.execute(query, params)
            self.db.conn.commit()
            ultimo_id = cursor.lastrowid
            if ultimo_id:
                print(f"Empleado '{nombre}' creado con ID: {ultimo_id}")
                return ultimo_id
            return None
        except Exception as e:
            print(f"Error al crear empleado: {e}")
            self.db.conn.rollback()
            return None
        finally:
            cursor.close()

    def leer(self, empleado_id):
        query = "SELECT * FROM empleado WHERE id = %s"
        resultado = self.db.execute(query, (empleado_id,), fetch=True)
        return resultado[0] if resultado else None

    def actualizar(self, empleado_id, **kwargs):
        campos = []
        valores = []
        for key, value in kwargs.items():
            campos.append(f"{key} = %s")
            valores.append(value)
        valores.append(empleado_id)
        set_clause = ", ".join(campos)
        query = f"UPDATE empleado SET {set_clause} WHERE id = %s"
        self.db.execute(query, tuple(valores))
        print(f"Empleado ID {empleado_id} actualizado.")
        return True

    def eliminar(self, empleado_id):
        query = "DELETE FROM empleado WHERE id = %s"
        self.db.execute(query, (empleado_id,))
        print(f"Empleado ID {empleado_id} eliminado.")
        return True

    def listar(self):
        query = "SELECT * FROM empleado"
        resultado = self.db.execute(query, fetch=True)
        return resultado or []
