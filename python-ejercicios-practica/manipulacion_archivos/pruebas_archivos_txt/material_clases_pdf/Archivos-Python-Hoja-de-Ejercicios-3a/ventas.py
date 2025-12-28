lista_venta = []

def agregar_producto(lista_venta,producto,cantidad):
    lista_venta.append({'producto': producto, 'cantidad': cantidad})
    return lista_venta
def actualizar_producto(lista_venta,producto,cantidad):
   for items in lista_venta:
       if items['producto'] == producto:
           items['cantidad'] == cantidad
          
    
    
           
lista_producto = []
lista = agregar_producto(lista_producto,'manzana',20)
print(lista)

producto_actualizado = actualizar_producto(lista_producto,'manzana',40)
print(producto_actualizado)