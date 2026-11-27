from pydantic import BaseModel

class socios(BaseModel):
    id: int
    nombre: str
    apellido: str
    actividad:bool