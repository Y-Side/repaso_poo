from tienda.tienda import Tienda
from tienda.models.libro import Libro
from tienda.models.pelicula import Pelicula
from tienda.models.videojuegos import Videojuego


mi_tienda = Tienda()
peli = Pelicula(productoId=101, titulo="Inception", precio=3.0, genero="Ciencia Ficción", duracion=148)
libro = Libro(productoId=102, titulo="Dune", precio=2.0, genero="Sci-Fi", autor="Frank Herbert")
juego = Videojuego(productoId=103, titulo="Elden Ring", precio=5.0, genero="RPG", plataforma="PS5")

print("--- Inicializando Tienda ---")
mi_tienda.agregar_producto(peli)
mi_tienda.agregar_producto(libro)
mi_tienda.agregar_producto(juego)

while True:
    print("\n========== TIENDA DE ALQUILER ==========")
    print("1. Mostrar inventario")
    print("2. Alquilar producto")
    print("3. Devolver producto")
    print("4. Salir")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        print("\n--- Inventario ---")
        mi_tienda.mostrar_inventario()
    elif opcion == "2":
        try:
            producto_id = int(input("ID del producto: "))
            dias = int(input("Días de alquiler: "))
            mi_tienda.alquilar_producto(producto_id, dias)
        except ValueError:
            print("\n Error: Ingrese números válidos para ID y días.")
    elif opcion == "3":
        try:
            producto_id = int(input("ID del producto a devolver: "))
            mi_tienda.devolver_producto(producto_id)
        except ValueError:
            print("\n Error: Ingrese un ID válido.")
    elif opcion == "4":
        print("\n¡Gracias por usar la tienda!")
        break
    else:
        print("\n Opción no válida. Intente de nuevo.")


