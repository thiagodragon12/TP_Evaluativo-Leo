from pydantic import BaseModel

class lista(BaseModel):
    id: int
    juego: int
    conservacion: str
    disponibilidad: bool