from models.prestamo import prestamos
from psycopg import Connection, errors
from fastapi import HTTPException
class Prestamos():
    def __init__(self):
        pass

    def validarlimite(self,conexion:Connection, id_socio: int):
        lim = conexion.execute("SELECT COUNT(*) AS total FROM prestamos WHERE persona = %s",(id_socio,)).fetchone()
        if lim["total"]>= 3:
            raise HTTPException(status_code=403, detail="El socio ya tiene 3 prestamos... y ese es el limite")
    def validacionSocio(self, conexion: Connection, id_socio: int):
        socio = conexion.execute(
            "SELECT actividad FROM socio WHERE id = %s", (id_socio,)
        ).fetchone()
        if socio is None:
            raise HTTPException(status_code=404, detail="No existe ese socio")
        if not socio["actividad"]:
            raise HTTPException(status_code=403,
                                detail="El socio no está activo, no puede tener préstamos")
    def validacionPrestamosVen(self, conexion: Connection, id_socio: int):
        vis =conexion.execute("SELECT COUNT(*) AS total FROM prestamos WHERE persona = %s AND estado = TRUE", (id_socio,)
            ).fetchone()
        if vis["total"] >= 1:
            raise HTTPException(status_code=403,
                                detail="El socio tiene uno o mas prestamos vencidos, ya no puede tener préstamos")
    def visualizar(self, conexion: Connection, estado:bool|None = None):
        res = conexion.execute("""
        SELECT
            p.id AS id,
            p.estado AS vencimiento,
            j.titulo AS juego,
            l.conservacion AS estado,
            s.nombre AS socio,
            s.apellido AS apellidoS 
        FROM "prestamos" p
        LEFT JOIN socio AS s
            ON s.id = p.persona
        LEFT JOIN "consoleList" AS l
            ON l.id = p.lista
        LEFT JOIN juegos AS j
            ON j.id = p.lista""").fetchall()
        if estado:
                    return conexion.execute("SELECT * FROM prestamos WHERE estado = %s",(estado,)).fetchone()
        return[dict(item) for item in res]

    def crearJ(self, pres: prestamos, conexion: Connection):
        if (
            not pres.id or pres.id == 0
            or pres.estado is None
            or not pres.lista or pres.lista == 0
            or not pres.persona or pres.persona == 0
        ):
            raise HTTPException(status_code=400, detail="Falta rellenar uno de los datos")
        try:
                self.validarlimite(conexion,pres.persona)
                self.validacionSocio(conexion, pres.persona)
                self.validacionPrestamosVen(conexion, pres.persona)
                item = conexion.execute(
                    'SELECT disponibilidad FROM "consoleList" WHERE id = %s FOR UPDATE',
                    (pres.lista,),
                ).fetchone()

                if item is None:
                    raise HTTPException(status_code=404, detail="No existe esa lista")
                if not item["disponibilidad"]:
                    raise HTTPException(status_code=409,
                                        detail="Esa lista ya está en uso en otro préstamo")

                conexion.execute(
                    "INSERT INTO prestamos (id, estado, persona, lista) VALUES (%s, %s, %s, %s)",
                    (pres.id, pres.estado, pres.persona, pres.lista),
                )
                conexion.execute(
                    'UPDATE "consoleList" SET disponibilidad = false WHERE id = %s',
                    (pres.lista,),
                )
                conexion.commit()
        except HTTPException:
                conexion.rollback()
                raise
        except errors.UniqueViolation:
                conexion.rollback()
                raise HTTPException(status_code=409, detail="Ya existe un préstamo con ese id")
        except Exception as e:
                conexion.rollback()
                print(repr(e))
                raise HTTPException(status_code=500, detail="No se pudo crear el préstamo")
        return "Préstamo creado"

    def modificarJ(self, pres: prestamos,conexion:Connection):
        try:
            self.validarlimite(conexion,pres.persona)
            self.validacionSocio(conexion, pres.persona)
            self.validacionPrestamosVen(conexion, pres.persona)
            actual = conexion.execute(
                "SELECT lista FROM prestamos WHERE id = %s FOR UPDATE", (pres.id,)
            ).fetchone()
            if actual is None:
                raise HTTPException(status_code=404, detail="No existe un préstamo con ese id")

            lista_vieja = actual["lista"]
            cambia_lista = pres.lista != lista_vieja

            if cambia_lista:
                nueva = conexion.execute(
                    'SELECT disponibilidad FROM "consoleList" WHERE id = %s FOR UPDATE',
                    (pres.lista,),
                ).fetchone()
                if nueva is None:
                    raise HTTPException(status_code=404, detail="No existe esa lista")
                if not nueva["disponibilidad"]:
                    raise HTTPException(status_code=409,
                                        detail="Esa lista ya está en uso en otro préstamo")

            conexion.execute(
                "UPDATE prestamos SET estado = %s, persona = %s, lista = %s WHERE id = %s",
                (pres.estado, pres.persona, pres.lista, pres.id),
            )
            if cambia_lista:
                conexion.execute(
                    'UPDATE "consoleList" SET disponibilidad = true WHERE id = %s',
                    (lista_vieja,),
                )
                conexion.execute(
                    'UPDATE "consoleList" SET disponibilidad = false WHERE id = %s',
                    (pres.lista,),
                )

            conexion.commit()
        except HTTPException:
            conexion.rollback()
            raise
        except Exception as e:
            conexion.rollback()
            print(repr(e))
            raise HTTPException(status_code=500, detail="No se pudo modificar el préstamo")
        return "Préstamo modificado exitosamente"
    
    def borrarJ(self,conexion: Connection, id: int):
        try:
            fila = conexion.execute(
                "DELETE FROM prestamos WHERE id = %s RETURNING lista", (id,)
            ).fetchone()
            if fila is None:
                raise HTTPException(status_code=404, detail="No existe un préstamo con ese id")
            conexion.execute(
                'UPDATE "consoleList" SET disponibilidad = true WHERE id = %s',
                (fila["lista"],),
            )
            conexion.commit()
        except HTTPException:
            conexion.rollback()
            raise
        except Exception:
            conexion.rollback()
            raise HTTPException(status_code=500, detail="No se pudo borrar el préstamo")
        return "Préstamo borrado y lista liberada"