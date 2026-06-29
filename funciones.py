import csv
import json
ARCHIVO_JSON = "json_parcial.json"




def listar_producto(productos):
    if len(productos) == 0:
        print("\nNo hay productos registrados.")
        return

    for producto in productos: 
        print("\n-------------------------------------")
        print(f"id: {producto['id']} | nombre: {producto['nombre']}")
        print(f"categoria: {producto['categoria']}")
        print(f"precio: {producto['precio']}")
        print(f"stock: {producto['stock']}")
        


def agregar_producto(productos):
    try:
        nuevo_id = max([producto["id"] for producto in productos], default=0) + 1
        nombre = input("Nombre: ").strip()
        categoria = input("categoria: ").strip()
        precio = input("precio: ").strip()
        stock = int(input("stock: "))
        if stock < 0:
            print("Cantidad inválida.")

            return
        nuevo_producto = {
            "id": nuevo_id,
            "nombre": nombre,
            "precio":precio,
            "categoria": categoria,
            "stock": stock,
        }

        productos.append(nuevo_producto)

        print("producto agregado correctamente.")

    except ValueError:
        print("Error: ingrese datos válidos.")



def buscar_producto(productos):
    nombre = input("Ingrese el producto a buscar: ").lower()

    encontrado = False

    for product in productos:
        if nombre in product["nombre"].lower():
            print("\n-------------------------------------")
            print(f"ID: {product['id']}")
            print(f"nombre: {product['nombre']}")
            print(f"precio: {product['precio']}")
            print(f"Categoría: {product['categoria']}")
            print(f"stock: {product['stock']}")
            
            encontrado = True

    if not encontrado:
        print("No se encontró el producto, pruebe nuevamente.")



def modificar_stock(productos):
    try:
        id_buscar = int(input("Ingrese ID del produtco q quiere buscar: "))

        for producto in productos:
            if producto["id"] == id_buscar:

                nueva_cantidad = int(
                    input("Nuevo stock : "))

                if nueva_cantidad < 0:
                    print("Cantidad inválida.")
                    return

                producto["stock"] = nueva_cantidad

                print("Cantidad actualizada.")
                return

        print("producto no encontrado.")

    except ValueError:
        print("Ingrese valores válidos.")




def eliminar_producto(productos):
    try:
        id_buscar = int(input("Ingrese ID del libro a eliminar: "))

        for producto in productos:
            if producto["id"] == id_buscar:
                productos.remove(producto)
                print("producto eliminado correctamente.")
                return

        print("producto no encontrado.")

    except ValueError:
        print("ID inválido.")


def mostrar_por_categoria(productos):
    categoria = input("Ingrese categoría: ").lower()

    encontrados = False

    for producto in productos:
        if producto["categoria"].lower() == categoria:
            print(
                f"{producto['id']} - {producto['nombre']} -({producto['categoria']} - ({producto['precio']} -({producto['stock']})")
            encontrados = True

    if not encontrados:
        print("No hay Productos en esa categoría.")



def exportar_csv(productos):

    with open("reporte_producto.csv", "w",
              newline="", encoding="utf-8") as archivo:

        campos = [
            "id",
            "nombre",
            "categoria",
            "precio",
            "stock",
        ]

        escritor = csv.DictWriter(
            archivo,
            fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(productos)

    print("Reporte exportado correctamente.")





def mostrar_estadisticas(productos):

    if len(productos) == 0:
        print("No hay datos.")
        return

    cantidad_de_productos = len(productos)

    total_stock = sum(producto["stock"] for producto in productos)

    precio_mas_bajo = min(productos, key=lambda x: x["precio"])

    precio_mas_alto = max(productos, key=lambda x: x["precio"])

    categorias = {}

    for producto in productos:
        categoria = producto["categoria"]

        if categoria in categorias:
            categorias[categoria] += 1
        else:
            categorias[categoria] = 1

    print("\n========== ESTADÍSTICAS ==========")
    print(f"Cantidad de productos totales: {cantidad_de_productos}")
    print(f"Total del stock: {total_stock}")

    print(
        f"precio mas bajo: {precio_mas_bajo['precio']} ({precio_mas_bajo['precio']})")

    print(
        f"precio mas alto: {precio_mas_alto['precio']} ({precio_mas_alto['precio']})")

    print("\n stock por categoría:")

    for categoria, stock in categorias.items():
        print(f"{categoria}: {stock}")


def guardar_productos(productos):
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
        json.dump(productos, archivo, indent=4, ensure_ascii=False)




def leer_json():
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error al leer el archivo JSON.")
        return []