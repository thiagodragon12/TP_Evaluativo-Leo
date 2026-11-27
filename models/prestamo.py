from pydantic import BaseModel

class prestamos(BaseModel):
    id: int
    estado: bool
    lista: int
    persona: int