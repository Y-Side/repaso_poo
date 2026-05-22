from tienda.models.plantilla import ItemAlquiler

class Tienda:
    def __init__(self):
        self.__inventario = []

    def agregar_producto(self, item: ItemAlquiler):
        self.__inventario.append(item)
    
    def mostrar_inventario(self):
        for item in self.__inventario:
            estado = "Disponible" if item.get_disponible() else "Alquilado"
            print(f"ID: {item.get_productoId()} | {item.get_titulo()} ({item.get_genero()}) - Tarifa Base: ${item.get_precio()} | [{estado}]")

    def alquilar_producto(self, productoId: int, dias: int):
        for item in self.__inventario:
            if item.get_productoId() == productoId:
                if item.alquilar():
                    costo_total = item.calcular_precio(dias)
                    print("\n✓ ¡Alquiler Exitoso!")
                    print(f"Artículo: {item.get_titulo()}")
                    print(f"Días: {dias} | Total a pagar: ${costo_total:.2f}")
                    return
                else:
                    print(f"\n Lo sentimos, '{item.get_titulo()}' ya se encuentra alquilado.")
                    return
        print(f"\n Error: El producto con ID {productoId} no existe en la tienda.")

    def devolver_producto(self, productoId: int):
        for item in self.__inventario:
            if item.get_productoId() == productoId:
                if item.devolver():
                    print(f"\n✓ '{item.get_titulo()}' devuelto correctamente.")
                    return
                else:
                    print(f"\n '{item.get_titulo()}' ya estaba disponible.")
                    return
        print(f"\n Error: El producto con ID {productoId} no existe en la tienda.")
