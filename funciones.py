import sqlite3


# ------------------------------------------------#
#           Agregar producto
# ------------------------------------------------#
def agregar_producto(cursor, conexion):
    # Ingreso de datos de tipo string
    nombre = input("Ingrese el nombre del producto: ").strip()
    descripcion = input("Ingrese la descripción del producto: ").strip()
    categoria = input("Ingrese la categoria del producto: ").strip()
    # Comprobación de que no hayan inconsistencias
    if not nombre:
        print("Nombre no válido.")
        return

    if not descripcion:
        print("Descripción no válida.")
        return

    if not categoria:
        print("Categoría no válida.")
        return
    # Ingreso y comprobación de datos númericos
    while True:  # bucle while para seguir solicitando el precio y cantidad, no volviendo al inicio
        entrada_cantidad = input(
            "Ingrese la cantidad de producto/s que hay (o 'cancelar'): "
        ).strip()
        if entrada_cantidad.lower() == "cancelar":
            print("Carga cancelada.")
            return
        try:
            cantidad = int(entrada_cantidad)
            break
        except ValueError:
            print("La cantidad ingresada no es válida.")

    while True:
        try:
            precio = float(input("Ingrese el precio del producto por unidad: "))
            break
        except ValueError:
            print("El precio ingresado no es válido.")
    # Ejecución y guardado de datos en DB.
    cursor.execute(
        """
        INSERT INTO productos(nombre,descripcion,categoria,cantidad,precio)
        VALUES(?,?,?,?,?)
        """,
        (nombre, descripcion, categoria, cantidad, precio),
    )

    conexion.commit()

    print("\nProducto agregado")


# ------------------------------------------------#
#           Mostrar producto
# ------------------------------------------------#


def mostrar_producto(producto):  # Función de mostrar producto en el diccionario
    print(
        f'ID:{producto["id"]} | '
        f'{producto["nombre"]} | '
        f'{producto["descripcion"]}|'
        f'{producto["categoria"]}|'
        f'{producto["cantidad"]}|'
        f'${producto["precio"]:.2f}|'
    )


# ------------------------------------------------#
#           Ver lista de productos
# ------------------------------------------------#


# Ejecución de ver la lista de productos
def ver_productos(cursor):
    cursor.execute("""
        SELECT * FROM productos
        """)

    productos = cursor.fetchall()  # toma posesión de todo el contenido de la base SQL

    if len(productos) == 0:

        print("No hay productos.")
        return

    print("\nProductos en base: ")

    for (
        fila
    ) in productos:  # iteración del extracto del contenido en formato diccionario.
        producto = {
            "id": fila[0],
            "nombre": fila[1],
            "descripcion": fila[2],
            "categoria": fila[3],
            "cantidad": fila[4],
            "precio": fila[5],
        }
        mostrar_producto(producto)


# ------------------------------------------------#
#           Actualización de producto
# ------------------------------------------------#


def actualizar_producto(cursor, conexion):
    ver_productos(cursor)
    try:
        actualizar_id_usuario = int(
            input("Ingrese el ID del producto que desea actualizar: ")
        )

    except ValueError:
        print("Ha ingresado un carácter no válido.")
        return

    cursor.execute(
        "SELECT * FROM productos WHERE id = ?", (actualizar_id_usuario,)
    )  # ejecución para búsqueda del ID solicitado por el usuario.
    producto = cursor.fetchone()

    if not producto:
        print("ID no encontrado.")
        return
    # A partir de aquí hay todas funciones de cambio de cada campo del producto seleccionado
    cambio_nombre = input("Ingrese el nuevo nombre del producto: ")
    cambio_descripcion = input("Ingrese la nueva descripción del producto: ")
    cambio_categoria = input("Ingrese la nueva categoría del producto: ")

    if not cambio_nombre:
        print("Nombre no válido.")
        return

    if not cambio_descripcion:
        print("Descripción no válida.")
        return

    if not cambio_categoria:
        print("Categoría no válida.")
        return

    while True:
        try:
            cambio_cantidad = int(input("Ingrese la nueva cantidad de producto/s: "))
            break
        except ValueError:
            print("\nLa cantidad ingresada no es válida.")

    while True:
        try:
            cambio_precio = float(
                input("Ingrese el nuevo precio del producto por unidad: ")
            )
            break
        except ValueError:
            print("\nEl precio ingresado no es válido.")

    # Ejecución y guardado de datos en DB.
    try:
        cursor.execute(
            """
            UPDATE productos 
            SET nombre = ?,descripcion = ?,categoria = ?,cantidad = ?,precio = ?
            Where id = ?
            """,
            (
                cambio_nombre,
                cambio_descripcion,
                cambio_categoria,
                cambio_cantidad,
                cambio_precio,
                actualizar_id_usuario,
            ),
        )
        conexion.commit()
        print("\nValor/es del producto actualizado/s.")
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al actualizar: {error}")


# ------------------------------------------------#
#           Eliminación de producto
# ------------------------------------------------#


# Funcion para eliminar producto mediante búsqueda de ID.
def eliminar_producto(cursor, conexion):
    ver_productos(cursor)
    try:
        eliminar_id = int(input("Ingrese el ID del producto que desea eliminar: "))

    except ValueError:
        print("Ha ingresado un carácter no válido.")
        return

    cursor.execute("SELECT * FROM productos WHERE id = ?", (eliminar_id,))
    producto = cursor.fetchone()

    if not producto:
        print("ID no encontrado.")
        return
    # Confirmación de eliminación del producto seleccionado
    confirmacion_eliminar = (
        input("¿Seguro que desea eliminar el producto?, escriba si/s para confirmar: ")
        .strip()
        .lower()
    )
    if confirmacion_eliminar == "si" or confirmacion_eliminar == "s":
        cursor.execute("DELETE FROM productos WHERE id = ?", (eliminar_id,))
        print("Producto eliminado.")
        conexion.commit()
    else:
        print("Acción cancelada.")
        return


# ------------------------------------------------#
#           Búsqueda de producto
# ------------------------------------------------#


def buscar_producto(cursor):

    ver_productos(cursor)
    try:
        busqueda_menu = int(
            input("\nElija por qué campo buscar (1.ID, 2.Nombre, 3.Categoria)")
        )
    except ValueError:
        print("El valor ingresado no es válido.")
        return
    match busqueda_menu:  # Menú de búsqueda dependiendo la elección del usuario
        case 1:
            try:
                producto_buscado = int(input("\nIngrese el ID del producto a buscar: "))
                cursor.execute(
                    """
                SELECT *
                FROM productos
                WHERE ID = ?
                """,
                    (producto_buscado,),
                )
            except ValueError:
                print("El valor ingresado no es un ID válido.")
                return  # Abortamos la función limpiamente si la entrada no es entera
        case 2:
            producto_buscado = input(
                "\nIngrese el nombre del producto a buscar: "
            ).strip()

            if not producto_buscado:
                print("Debe ingresar un nombre.")
                return

            cursor.execute(
                """
            SELECT *
            FROM productos
            WHERE nombre LIKE ?
            """,
                ("%" + producto_buscado + "%",),
            )
        case 3:
            producto_buscado = input(
                "\nIngrese la categoría de la producto a buscar: "
            ).strip()

            if not producto_buscado:
                print("Debe ingresar un categoría.")
                return

            cursor.execute(
                """
            SELECT *
            FROM productos
            WHERE categoria LIKE ?
            """,
                ("%" + producto_buscado + "%",),
            )

        case _:
            print("Opción no válida.")
            return

    resultados = cursor.fetchall()

    if len(resultados) == 0:

        print("No se encontraron resultados")
        return

    for fila in resultados:
        producto = {
            "id": fila[0],
            "nombre": fila[1],
            "descripcion": fila[2],
            "categoria": fila[3],
            "cantidad": fila[4],
            "precio": fila[5],
        }
        mostrar_producto(producto)


# ------------------------------------------------#
#           Reporte de producto/s
# ------------------------------------------------#


def reporte_producto(cursor):
    while True:
        try:
            limite_usuario = float(
                input(
                    "Ingrese el número para hacer el reporte de cantidad igual o menor: "
                )  # Ingreso para la búsqueda específica y generación del resumen.
            )
            break
        except ValueError:
            print("Ingreso un valor que no es numérico.")

    cursor.execute(
        """
        SELECT *
        FROM productos
        WHERE cantidad <= ?
        """,
        (limite_usuario,),
    )

    resultados = cursor.fetchall()

    if len(resultados) == 0:

        print("No se encontraron resultados")
        return

    for fila in resultados:
        producto = {
            "id": fila[0],
            "nombre": fila[1],
            "descripcion": fila[2],
            "categoria": fila[3],
            "cantidad": fila[4],
            "precio": fila[5],
        }
        mostrar_producto(producto)
