from tienda.models.plantilla import ItemAlquiler

class Libro(ItemAlquiler):
    __autor: str
    def __init__(self, productoId: int, titulo: str, precio: float, genero: str, autor: str):
        super().__init__(productoId, titulo, precio, genero)
        self.__autor = autor

    def get_autor(self):
        return self.__autor
        
    def set_autor(self, autor: str):
        self.__autor = autor

    def calcular_precio(self, dias):
        if dias > 3:
            return (self.get_precio() * 1.15) * dias
        return self.get_precio() * dias