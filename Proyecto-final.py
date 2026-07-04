import sqlite3
from funciones import *

# conexión a la base de datos de inventario.db #
conexion = sqlite3.connect("inventario.db")  # en caso de DB inexistente, se genera
cursor = conexion.cursor()  # Puente necesario para trabajo
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos (
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT NOT NULL CHECK(nombre <> ""),
descripcion TEXT NOT NULL CHECK(descripcion <> ""),
categoria TEXT NOT NULL CHECK(categoria <> ""),
cantidad INTEGER NOT NULL CHECK(cantidad >= 0),
precio REAL NOT NULL CHECK(precio >= 0)
)
""")
conexion.commit()
while True:

    print("\nBienvenido al inventario de la empresa, ingrese el número para seguir:")
    print("1. Agregar producto")
    print("2. Mostrar productos registrados")
    print("3. Actualizar datos del producto")
    print("4. Eliminar producto")
    print("5. Buscar producto mediante ID/Nombre/Categoria.")
    print("6. Hacer reporte de productos con criterio del usuario")
    print("7. Salir")

    opcion = input("Seleccioná una opción: ")
    match opcion:
        case "1":
            agregar_producto(cursor, conexion)
        case "2":
            ver_productos(cursor)
        case "3":
            actualizar_producto(cursor, conexion)
        case "4":
            eliminar_producto(cursor, conexion)
        case "5":
            buscar_producto(cursor)
        case "6":
            reporte_producto(cursor)
        case "7":
            print("\nCerrando el programa, gracias por usarlo.")
            break
        case _:
            print("\nOpción no válida, reintente nuevamente.")

conexion.close()
