from models.lista import lista
from psycopg import Connection
from abc import ABC, abstractmethod
class clasificacion(ABC):
    @abstractmethod
    def visualizar(self, conexion: Connection):
        pass
    @abstractmethod
    def crearJ(self, list: lista, conexion: Connection):
        pass
    @abstractmethod
    def modificarJ(self, list: lista,conexion:Connection):
        pass
    @abstractmethod
    def borrarJ(self,conexion: Connection, id: int):
        pass