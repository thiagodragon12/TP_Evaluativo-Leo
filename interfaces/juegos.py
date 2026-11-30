from abc import ABC, abstractmethod
from models.juego import Juego
from psycopg import Connection

class Juegos(ABC):
    @abstractmethod
    def visualizar(self, conexion: Connection, titulo: str |None = None, consola: str | None = None, clasificacion: str | None = None, genero: str| None = None):
        pass
    @abstractmethod
    def crearJ(self, game: Juego, conexion: Connection):
        pass
    @abstractmethod
    def modificarJ(self, game: Juego, conexion:Connection):
        pass
    @abstractmethod
    def borrarJ(self,conexion: Connection, id: int):
        pass