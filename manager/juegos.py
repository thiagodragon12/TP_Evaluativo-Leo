from models.juego import Juego
from psycopg import Connection, errors
from fastapi import HTTPException
class Jueguitosretro():
    def __init__(self):
        pass

    def visualizar(self, conexion: Connection, titulo: str |None = None, consola: str | None = None, clasificacion: str | None = None, genero: str| None = None):
        if titulo:
            return conexion.execute("SELECT * FROM juegos WHERE titulo = %s",(titulo,)).fetchone()
        if consola:
            return conexion.execute("SELECT * FROM juegos WHERE consola = %s",(consola,)).fetchone()
        if clasificacion:
            return conexion.execute("SELECT * FROM juegos WHERE clasificacion = %s",(clasificacion,)).fetchone()
        if genero:
            return conexion.execute("SELECT * FROM juegos WHERE genero = %s",(genero,)).fetchone()
        res = conexion.execute("SELECT * FROM juegos").fetchall()
        return [dict(item) for item in res]

    def crearJ(self, game: Juego, conexion: Connection):
        if (
            not game.id or game.id == 0
            or not game.titulo or game.titulo =="string"
            or not game.consola or game.consola =="string"
            or not game.años or game.años == 0
            or not game.clasificacion or game.clasificacion =="string"
            or not game.genero or game.genero == "string"
        ):
            raise HTTPException(status_code=400, detail="Falta rellenar uno de los datos")
        try:
            conexion.execute("INSERT INTO juegos (id, titulo, consola,años, clasificacion, genero) VALUES (%s,%s,%s,%s,%s,%s)",(game.id,game.titulo,game.consola,game.años, game.clasificacion, game.genero))
            conexion.commit()
        except errors.UniqueViolation:
            conexion.rollback()
            raise HTTPException(status_code=409, detail="Ya hay un juego con esa id")
        except Exception:
            conexion.rollback()
            raise HTTPException(status_code=500, detail="No es posible crear el juego")
        return "Juegos Agregado Perfectamente"

    def modificarJ(self, game: Juego, conexion:Connection):
        mod= conexion.execute("UPDATE juegos SET titulo = %s, consola = %s, años = %s, clasificacion = %s, genero=%s WHERE id = %s",(game.titulo,game.consola,game.años,game.clasificacion,game.genero,game.id))
        if mod.rowcount == 0:
             raise HTTPException(status_code=404, detail="ERROR: id no existente")
        conexion.commit()
        return "Juego cambiado exitosamente"
    
    def borrarJ(self,conexion: Connection, id: int):
        bor = conexion.execute("DELETE FROM juegos WHERE id= %s",(id,))
        if bor.rowcount == 0:
            raise HTTPException(status_code=404, detail="ERROR: id no encontrada")
        conexion.commit()
        return "Juego borrado de la lista"