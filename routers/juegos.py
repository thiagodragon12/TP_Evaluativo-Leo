from fastapi import Depends, APIRouter
import psycopg, os
from database import getConexion
from manager.juegos import Jueguitosretro
from models.juego import Juego

router = APIRouter(prefix="/Juegos retro", tags =["Juegos"])

Jueguitosretro = Jueguitosretro()


@router.get("/visualizar-Juego")
def listar(conexion= Depends(getConexion),titulo: str| None = None,consola: str| None = None,clasificacion: str| None = None, genero: str|None = None):
    return Jueguitosretro.visualizar(conexion, titulo, consola, clasificacion, genero)

@router.post("/crear-juego")
def crear(game:Juego, conexion= Depends(getConexion)):
    return Jueguitosretro.crearJ(game,conexion)

@router.put("/modificar-juego")
def modificar(game:Juego,conexion= Depends(getConexion)):
    return Jueguitosretro.modificarJ(game, conexion)

@router.delete("/borrar-juego")
def borrar(id:int,conexion= Depends(getConexion)):
    return Jueguitosretro.borrarJ(conexion, id)