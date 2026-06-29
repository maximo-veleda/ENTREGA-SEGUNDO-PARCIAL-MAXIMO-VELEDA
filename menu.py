
from funciones import listar_producto, agregar_producto,buscar_producto, modificar_stock, eliminar_producto
from funciones import mostrar_por_categoria,exportar_csv,mostrar_estadisticas, leer_json, guardar_productos

def menu():

    productos = leer_json()

    while True:

        print("\n===== SISTEMA DE SUPERMERCADO =====")
        print("1. Listar Productos")
        print("2. Agregar Productos")
        print("3. Buscar Producto por Nombre")
        print("4. Modificar cantidad de Stock")
        print("5. Eliminar Producto")
        print("6. Mostrar Productos por categoría")
        print("7. Mostrar estadísticas")
        print("8. Exportar reporte CSV")
        print("9. Guardar y salir")

        opcion = input("Seleccione una opción: ")

        match opcion:

            case "1":
                listar_producto(productos)

            case "2":
                agregar_producto(productos)

            case "3":
                buscar_producto(productos)

            case "4":
                modificar_stock(productos)

            case "5":
                eliminar_producto(productos)

            case "6":
                mostrar_por_categoria(productos)

            case "7":
                mostrar_estadisticas(productos)

            case "8":
                exportar_csv(productos)

            case "9":
                guardar_productos(productos)
                print("Datos guardados correctamente.")
                print("Fin del programa.")
                break

            case _:
                print("Opción inválida.")


