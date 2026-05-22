from tienda.models.plantilla import ItemAlquiler

class Pelicula(ItemAlquiler):
    __duracion: int
    def __init__(self, productoId: int, titulo: str, precio: float, genero: str, duracion: int):
        super().__init__(productoId, titulo, precio, genero)
        self.__duracion = duracion

    def get_duracion(self):
        return self.__duracion

    def set_duracion(self, duracion: int):
        self.__duracion = duracion

    def calcular_precio(self, dias):
        return self.get_precio() * dias