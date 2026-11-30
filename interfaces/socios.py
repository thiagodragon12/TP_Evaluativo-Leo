from abc import ABC, abstractmethod
from models.socios import socios
from psycopg import Connection
class Socio(ABC):
    @abstractmethod
    def visualizar(self, conexion: Connection, nombre: str |None = None, apellido: str | None = None, actividad: bool | None = None):
        pass
    @abstractmethod
    def crearJ(self, persona: socios, conexion: Connection):
        pass
    @abstractmethod
    def modificarJ(self, persona: socios,conexion:Connection):
        pass
    @abstractmethod
    def borrarJ(self,conexion: Connection, id: int):
        pass