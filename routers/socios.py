from fastapi import Depends, APIRouter
import psycopg, os
from database import getConexion
from manager.socio import Personas
from models.socios import socios

router = APIRouter(prefix="/Socios", tags =["Gente Que Le Gustan Los Jueguitos"])

Personas = Personas()


@router.get("/visualizar-Personas")
def listar(conexion= Depends(getConexion),nombre: str| None = None,apellido: str| None = None, actividad: bool| None = None):
    return Personas.visualizar(conexion, nombre, apellido, actividad)

@router.post("/crear-Personas")
def crear(persona:socios, conexion= Depends(getConexion)):
    return Personas.crearJ(persona,conexion)

@router.put("/modificar-Personas")
def modificar(persona:socios,conexion= Depends(getConexion)):
    return Personas.modificarJ(persona, conexion)

@router.delete("/borrar-Personas")
def borrar(id:int,conexion= Depends(getConexion)):
    return Personas.borrarJ(conexion, id)