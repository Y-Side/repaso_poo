from tienda.models.plantilla import ItemAlquiler

class Videojuego(ItemAlquiler):
    __plataforma: str
    def __init__(self, productoId: int, titulo: str, precio: float, genero: str, plataforma: str):
        super().__init__(productoId, titulo, precio, genero)
        self.__plataforma = plataforma

    def get_plataforma(self):
        return self.__plataforma
        
    def set_plataforma(self, plataforma: str):
        self.__plataforma = plataforma

    def calcular_precio(self, dias):
        if self.__plataforma.lower() == "ps5":
            return (self.get_precio() * 1.30) * dias
        elif self.__plataforma.lower() == "xbox":
            return (self.get_precio() * 1.15) * dias        
        else: return self.get_precio() * dias
