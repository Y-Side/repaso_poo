from abc import ABC, abstractmethod
class ItemAlquiler(ABC):
    # Atributos privados para aplicar el encapsulamiento y proteger el estado de los objetos
    __productoId: int
    __genero: str
    __titulo: str
    __precio: float
    __disponible: bool
    def __init__(self, productoId: int, titulo: str, precio: float, genero: str):
        self.__productoId = productoId
        self.__titulo = titulo
        self.__precio = precio
        self.__genero = genero
        self.__disponible = True

    #Metodos getters para obtener el valor de los atributos de cada objeto
    def get_productoId(self):
        return self.__productoId
    def get_titulo(self):
        return self.__titulo
    def get_precio(self):
        return self.__precio
    def get_disponible(self):
        return self.__disponible
    def get_genero(self):
        return self.__genero

    #Metodos setters para asignarle un valor a cada atributo de cada objeto
    def set_genero(self, genero: str):
        self.__genero = genero
    def set_disponible(self, disponible: bool):
        self.__disponible = disponible
    def set_productoId(self, productoId: int):
        self.__productoId = productoId
    def set_titulo(self, titulo: str):
        self.__titulo = titulo
    def set_precio(self, precio: float):
        self.__precio = precio

    #metodos
    def alquilar(self):
        if self.__disponible:
            self.__disponible = False
            return True
        else:
            return False

    def devolver(self):
        if not self.__disponible:
            self.__disponible = True
            return True
        else:
            return False

    @abstractmethod
    def calcular_precio(self, dias: int):
        pass