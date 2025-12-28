""" Ejercicio: Gestión de Inventario con Actualización de Stock y Precios
Tienes una tienda con varias categorías de productos. Debes:

Crear un diccionario que almacene productos como claves y dentro de cada producto almacene el nombre
, stock y precio como un diccionario.
Implementar una función que actualice el stock
 y precio de un producto si existe en el inventario. Si no existe, 
 debe agregarlo a la categoría correspondiente.
Implementar una funcion para calcular el valor total del inventario.
Mostrar el inventario al final de cada actualización para ver los cambios.
 """
inventario = {
    'Electrónica': {
        'Televisor': {'stock': 10, 'precio': 500},
        'Laptop': {'stock': 5, 'precio': 1000}
    },
    'Ropa': {
        'Camiseta': {'stock': 50, 'precio': 20},
        'Jeans': {'stock': 30, 'precio': 40}
    }
}
def actualizar_inventario(inventario,producto,precio,cantidad,categoria):
    categoria = inventario.setdefault(categoria,{})
    producto_info = categoria.setdefault(producto,{'precio': 0,'stock': 0})
    producto_info['stock'] = cantidad
    producto_info['precio'] = precio
    for nom_catg,product in inventario.items():
        print(f"\nCATEGORIA:{nom_catg}")
        print("")
        for productos,detalles in product.items():
            print(f"PRODUCTO :{productos}")
            print(f" PRECIO : {detalles['precio']}")
            print(f" STOCK : {detalles['stock']}")

def valor_total(inventario,categoria,producto,comprado):
   if categoria in inventario and producto in inventario[categoria]:
       if inventario[categoria][producto]['stock'] >= comprado:
           inventario[categoria][producto]['stock'] -= comprado
           print(inventario)
           valor_total_inventario(inventario,categoria,producto,comprado)
       else:
           print("no quedan stock")

def valor_total_inventario(inventario,categoria,producto,cantidad):
    precio_producto = inventario[categoria][producto]['precio']
    total = precio_producto * cantidad
    print(f"el valor total de la compra es de {total}")




actualizar_inventario(inventario,'coco',100,16,'alimento')

valor_total(inventario,'Ropa','Camiseta',20)
