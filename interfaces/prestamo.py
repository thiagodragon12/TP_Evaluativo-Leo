from models.prestamo import prestamos
from psycopg import Connection
from abc import ABC, abstractmethod

class Prestamo(ABC):
    @abstractmethod
    def validarlimite(self,conexion:Connection, id_socio: int):
        pass
    @abstractmethod
    def validacionSocio(self, conexion: Connection, id_socio: int):
        pass
    @abstractmethod
    def validacionPrestamosVen(self, conexion: Connection, id_socio: int):
        pass
    @abstractmethod
    def visualizar(self, conexion: Connection, estado:bool|None = None):
        pass
    @abstractmethod
    def crearJ(self, pres: prestamos, conexion: Connection):
        pass
    @abstractmethod
    def modificarJ(self, pres: prestamos,conexion:Connection):
        pass
    @abstractmethod
    def borrarJ(self,conexion: Connection, id: int):
        pass