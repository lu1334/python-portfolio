

"""Tienes una tienda que vende diferentes categorías de productos
. Cada categoría contiene varios productos, y cada producto tiene un precio 
y una cantidad en stock. Debes realizar las siguientes operaciones:

	1.	Crear un diccionario que almacene las categorías como claves,
 y cada categoría debe contener otro diccionario con los productos, el precio y el stock.
	2.	Agregar un nuevo producto a una categoría existente.
	3.	Actualizar el precio o la cantidad en stock de un producto existente.
	4.	Eliminar un producto de una categoría.
	5.	Calcular el valor total del inventario (precio * cantidad) de cada categoría
      y de toda la tienda."""
import numpy as np
tienda = {
    'electronica': {
        'Televisor': {'precio': 500, 'stock': 10},
        'Laptop': {'precio': 1000, 'stock': 5}
    },
    'ropa': {
        'Camiseta': {'precio': 20, 'stock': 50},
        'Jeans': {'precio': 40, 'stock': 30}
    }
}
def agregar_producto(tienda,categoria,producto,precio,cantidad):
    categoria = tienda.setdefault(categoria,{})
    categoria.setdefault(producto,{})
    categoria[producto]['precio']= precio
    categoria[producto]['stock']=cantidad
   
    print(tienda)
def actualizar_producto(tienda,categoria,producto,precio):
    if categoria in tienda and producto in tienda[categoria]:
        tienda[categoria][producto]['precio']=precio
        print("precio",precio,"actualizado")
        mostrar_tienda(tienda)
    else:
        print("el producto no se encuentra")
def mostrar_tienda(tienda):
    for categoria,producto in tienda.items():
        print(f"categoria {categoria}")
        print("")
        for producto,detalles in producto.items():
            print(f"producto : {producto}")
            print(f"precio: {detalles['precio']}")
            print(f"stock: {detalles['stock']}")
            print("")
def eliminar_producto(tienda,categoria,producto):
    if categoria in tienda and producto in tienda[categoria]:
        del tienda[categoria][producto]
        print(f"producto",producto,"eliminado de la tienda")
        mostrar_tienda(tienda)
        

def calcular_valor_total(tienda):
    total_tienda = 0
    for categoria,producto in tienda.items():
        for detalles in producto.values():
            total_venta_x_categoria = detalles['stock'] * detalles['precio']
            total_tienda += total_venta_x_categoria

            print(f"categoria {categoria}: venta : {total_venta_x_categoria}")
    print(f"la venta total de la tienda es {total_tienda}")

    return total_venta_x_categoria,total_tienda
    
agregar_producto(tienda,'ropa','gorra',11,16)

actualizar_producto(tienda,'electronica','Laptop',2000)

eliminar_producto(tienda,'ropa','Jeans')

total_ventas,total_tienda = calcular_valor_total(tienda)
