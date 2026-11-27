from fastapi import Depends, APIRouter
import psycopg, os
from database import getConexion
from manager.lista import Listas
from models.lista import lista

router = APIRouter(prefix="/Listas", tags =["lista de los juegos"])
Listas = Listas()
@router.get("/visualizar-listas")
def visualizar(conexion=Depends(getConexion)):
    return Listas.visualizar(conexion)

@router.post("/crear-Listas")
def crear(list:lista, conexion= Depends(getConexion)):
    return Listas.crearJ(list,conexion)

@router.put("/modificar-Listas")
def modificar(list:lista,conexion= Depends(getConexion)):
    return Listas.modificarJ(list, conexion)

@router.delete("/borrar-Listas")
def borrar(id:int,conexion= Depends(getConexion)):
    return Listas.borrarJ(conexion, id)