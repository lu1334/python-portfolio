""" Crea un programa que permita gestionar las ventas de una tienda. Utiliza una
estructura de datos adecuada para almacenar la información de las ventas
(por ejemplo, una lista de diccionarios). Implementa dos funciones, una para
agregar el producto vendido con su precio y otro para mostrar las ventas de
productos con sus respectivos precios.
(La base de datos puede tener la forma [{“Producto”: producto1, “Precio”:
precio1}, {“Producto”: producto2, “Precio”: precio2}…]) """

base_datos = []

def producto_vendido(producto,precio):
    venta = {'producto': producto,
             'precio':precio,
             }
    base_datos.append(venta)
    print(base_datos)
def mostrar_ventas(base_datos):
    for producto,precio in base_datos:
        print(f"producto: {producto}\n precio: {precio}")

producto_vendido('camisa',10)
