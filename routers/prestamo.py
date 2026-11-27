from fastapi import Depends, APIRouter
import psycopg, os
from database import getConexion
from manager.prestamo import Prestamos
from models.prestamo import prestamos

router = APIRouter(prefix="/Prestamos", tags =["prestamos de los juegos"])
Prestamos = Prestamos()
@router.get("/visualizar-listas")
def visualizar(conexion=Depends(getConexion)):
    return Prestamos.visualizar(conexion)

@router.post("/crear-rePrestamos")
def crear(pres:prestamos, conexion= Depends(getConexion)):
    return Prestamos.crearJ(pres,conexion)

@router.put("/modificar-Prestamos")
def modificar(pres:prestamos,conexion= Depends(getConexion)):
    return Prestamos.modificarJ(pres, conexion)

@router.delete("/borrar-Prestamos")
def borrar(id:int,conexion= Depends(getConexion)):
    return Prestamos.borrarJ(conexion, id)