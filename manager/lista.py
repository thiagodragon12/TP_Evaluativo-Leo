from models.lista import lista
from psycopg import Connection, errors
from fastapi import HTTPException
class Listas():
    def __init__(self):
        pass

    def visualizar(self, conexion: Connection):
        res = conexion.execute("""
        SELECT
            l.id AS listaid,
            j.titulo AS titulojuego,
            j.consola AS consolajuego,
            j.clasificacion AS clasificacion,
            l.conservacion AS conservacion,
            l.disponibilidad AS disponibilidad
        FROM "consoleList" l
        LEFT JOIN juegos AS j
            ON j.id = l.juego """).fetchall()
        return[dict(item) for item in res]

    def crearJ(self, list: lista, conexion: Connection):
        if (
            not list.id or list.id == 0
            or not list.conservacion or list.conservacion =="string"
            or list.disponibilidad is None
            or not list.juego or list.juego == 0
        ):
            raise HTTPException(status_code=400, detail="Falta rellenar uno de los datos")
        try:
            conexion.execute("""INSERT INTO "consoleList" (id,juego, conservacion, disponibilidad) VALUES (%s,%s,%s,%s)""",(list.id,list.juego,list.conservacion,list.disponibilidad,))
            conexion.commit()
        except errors.UniqueViolation:
            conexion.rollback()
            raise HTTPException(status_code=409, detail="Ya hay una lista con esa id")
        except Exception:
            conexion.rollback()
            raise HTTPException(status_code=500, detail="No es posible crear a esta list")
        return "lista Agregado Perfectamente"

    def modificarJ(self, list: lista,conexion:Connection):
        mod= conexion.execute("""UPDATE "consoleList" SET juego = %s, conservacion = %s, disponibilidad = %s WHERE id = %s""",(list.juego,list.conservacion,list.disponibilidad,list.id))
        if mod.rowcount == 0:
             raise HTTPException(status_code=404, detail="ERROR: id no existente")
        conexion.commit()
        return "list cambiada exitosamente"
    
    def borrarJ(self,conexion: Connection, id: int):
        bor = conexion.execute("""DELETE FROM "consoleList" WHERE id= %s""",(id,))
        if bor.rowcount == 0:
            raise HTTPException(status_code=404, detail="ERROR: id no encontrada")
        conexion.commit()
        return "list borrada de la lista"