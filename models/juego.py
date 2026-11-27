from pydantic import BaseModel

class Juego(BaseModel):
    id: int
    titulo: str
    consola: str
    años:int
    clasificacion: str
    genero: str