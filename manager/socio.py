from models.socios import socios
from psycopg import Connection, errors
from fastapi import HTTPException
class Personas():
    def __init__(self):
        pass

    def visualizar(self, conexion: Connection, nombre: str |None = None, apellido: str | None = None, actividad: bool | None = None):
        if nombre:
            return conexion.execute("SELECT * FROM socio WHERE nombre = %s",(nombre,)).fetchone()
        if apellido:
            return conexion.execute("SELECT * FROM socio WHERE apellido = %s",(apellido,)).fetchone()
        if actividad:
            return conexion.execute("SELECT * FROM socio WHERE actividad = %s",(actividad,)).fetchone()
        
        res = conexion.execute("SELECT * FROM socio").fetchall()
        return [dict(item) for item in res]

    def crearJ(self, persona: socios, conexion: Connection):
        if (
            not persona.id or persona.id == 0
            or not persona.nombre or persona.nombre =="string"
            or not persona.apellido or persona.apellido =="string"
            or persona.actividad is None
        ):
            raise HTTPException(status_code=400, detail="Falta rellenar uno de los datos")
        try:
            conexion.execute("INSERT INTO socio (id, nombre, apellido, actividad) VALUES (%s,%s,%s,%s)",(persona.id,persona.nombre,persona.apellido,persona.actividad,))
            conexion.commit()
        except errors.UniqueViolation:
            conexion.rollback()
            raise HTTPException(status_code=409, detail="Ya hay una Persona con esa id")
        except Exception:
            conexion.rollback()
            raise HTTPException(status_code=500, detail="No es posible crear a esta persona")
        return "persona Agregado Perfectamente"

    def modificarJ(self, persona: socios,conexion:Connection):
        mod= conexion.execute("UPDATE socio SET nombre = %s, apellido = %s, actividad = %s WHERE id = %s",(persona.nombre,persona.apellido,persona.actividad, persona.id))
        if mod.rowcount == 0:
             raise HTTPException(status_code=404, detail="ERROR: id no existente")
        conexion.commit()
        return "persona cambiada exitosamente"
    
    def borrarJ(self,conexion: Connection, id: int):
        bor = conexion.execute("DELETE FROM socio WHERE id= %s",(id,))
        if bor.rowcount == 0:
            raise HTTPException(status_code=404, detail="ERROR: id no encontrada")
        conexion.commit()
        return "persona borrada de la lista"