""" Descripción: Tienes una tienda que vende diferentes productos
Debes llevar un control del inventario con los productos, 
precios y cantidades usando arrays, listas y diccionarios. El sistema debe permitir:
Agregar productos al inventario.
Mostrar el inventario completo.
Calcular el valor total del inventario (precio * cantidad por producto).
Mostrar el producto con mayor valor en el inventario.
Datos iniciales:
Productos: ["manzanas", "bananas", "peras", "naranjas", "uvas"]
Precios: [0.5, 0.3, 0.75, 0.6, 0.8]
Cantidades: [50, 20, 30, 45, 25]
 """
import numpy as np

def agregar_productos(lista,dicc,producto,precio,cantidad):
    
    lista.append((producto,precio,cantidad))
    dicc[producto] = {'precio':precio, 'cantidad': cantidad}
    print(lista)
    print(dicc)
def agregar_diccionario(dicc,producto,precio,cantidad):
    dicc[producto]['precio'] = precio
    dicc[producto]['cantidad'] += cantidad
    print(dicc)
                
def mostrar_inventario(dicc,lista):
    print(lista)
    print(dicc)
        
def array_inventario(dicc):
    producto = np.array(list(dicc.keys()))
    precio = np.array([detalles['precio'] for detalles in dicc.values()])
    cantidad = np.array([detalles['cantidad'] for detalles in dicc.values()])
    suma_precio = np.sum(precio)
    suma_cantidad = np.sum(cantidad)
    valor_total_inventario = suma_precio * suma_cantidad
    promedio = np.mean(precio)
    index_mayor = np.argmax(precio)
    pro_mayor = producto[index_mayor]
    index_menor = np.argmin(precio)
    pro_menor = producto[index_menor]
    print(f"el valor total del producto es {valor_total_inventario}")
    print(f"el producto con el valor mayor es {pro_mayor}:{precio[index_mayor]}")
    print(f"el producto con el valor menor es {pro_menor}:{precio[index_menor]}")
    print(f"el promedio de la sexta es {promedio}")
    return valor_total_inventario,pro_mayor,pro_menor,promedio

def principal():
    lista = []
    dicc = {}
    print("""\nProductos: ["manzanas", "bananas", "peras", "naranjas", "uvas""")
    print("""Precios: [0.5, 0.3, 0.75, 0.6, 0.8]""")
    print("""Cantidades: [50, 20, 30, 45, 25]\n""")
    while True:
        print("del siguiente menu escoja una de las opciones")
        print("1:agregar articulos a la cesta")
        print("2:cambiar precio y cantidad del producto")
        print("3:mostrar inventario de la cesta")
        print("4:mostrar el valor total y el producto mayor  ")
        try:

            opciones = int(input("\ningrese una de la sigueintes opciones :"))
        except ValueError:
            print("no se aceptan caracteres")
            continue
            
            
        if opciones ==1 :
            producto = input("ingrese un producto :").lower().strip()
            if producto not in[item[0]for item in lista]:
                precio = float(input(" ingrese un precio :"))
                cantidad = int(input("ingrese la cantidad :"))
                agregar_productos(lista,dicc,producto,precio,cantidad)
                
            else:
                print(f"el producto {producto} ya se encuentra en la lista")
        elif opciones ==2:
            producto = input("ingrese el producto que desea :").lower().strip()
            if producto not in dicc:
                print("el producto no se encuentra en el inventario")
                continue
            else:
                precio = float(input("ingrese un nuevo precio para el producto :"))
                cantidad = int(input("ingrese la cantidad que desea añadirle al producto :"))
                agregar_diccionario(dicc,producto,precio,cantidad)

        elif opciones ==3:
            if len(lista) == 0:
                print("no existen productos que mostrar")
            else:
                mostrar_inventario(dicc,lista)

        elif opciones == 4: 
             valor_total_inventario,pro_mayor,pro_menor,promedio = array_inventario(dicc)
                
        elif opciones ==5:
            print(" fin del programa")
            break
principal()

            
                


    
    
