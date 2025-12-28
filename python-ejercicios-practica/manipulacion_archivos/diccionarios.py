ejercicio_diccionario = """.	Crea un diccionario llamado inventario en el que cada clave
 sea el nombre de un producto (por ejemplo, "manzana", "plátano", "naranja")
 y su valor sea otro diccionario que contenga:
	•	"precio": El precio unitario del producto.
	•	"cantidad": La cantidad en stock de ese producto.
	2.	Una vez creado el inventario inicial, realiza las siguientes acciones:
	•	Añadir un nuevo producto: Agrega un producto llamado "pera" con un precio de 1.5 y una cantidad de 20.
	•	Actualizar la cantidad de un producto: Supón que vendiste 5 unidades de "manzana",
      disminuye la cantidad en stock en consecuencia.
	•	Mostrar la información de un producto específico: Imprime el precio y la cantidad de "plátano".
	•	Calcular el valor total del inventario: Para cada producto, multiplica su precio por la cantidad en stock
      y suma todos estos valores para obtener el valor total de todo el inventario."""

with open("ejercicio_diccionario.txt","w") as archivo:
    for ejercicio in ejercicio_diccionario:
        archivo.write(ejercicio )
import os
if os.path.exists("ejercicio_diccionario"):
    os.remove("ejercicio_diccionario")

with open("ejercicio_diccionario.txt","r") as archivo:
   
    ejercicio = archivo.read()
    print("ejercicio sobre diccionario \n",ejercicio)
print("_"* 100)
inventario = {
              "manzana":{"precio":1.20,"cantidad":20},
              "platano":{"precio":1.50,"cantidad":10},
              "naranja":{"precio":3.00,"cantidad":30}
              }
def agregar_producto(inventario,producto,precio,cantidad):
    if producto in inventario:
        inventario[producto]['precio']= precio
        inventario[producto]['cantidad'] += cantidad
    else:
        inventario[producto] = {"precio":precio,"cantidad":cantidad}
    print(inventario)

def actualizar_producto(inventario,producto,resta_cantidad):
    if producto in inventario:
        inventario[producto]['cantidad'] -= resta_cantidad
        print(f"quedan {inventario[producto]['cantidad']} de {producto} ")
    else:
        print(f"el producto {producto} no se encuentra en el inventario ")
    print(inventario)

def mostrar_producto_especifico(inventario,producto):
    if producto in inventario:
        print(f"{producto}: {inventario[producto]}")
    else:
        print("lo siento el producto",producto,"no se encuentra en el inventario")

def calcular_valor_total(inventario):
    total = 0
    for producto,item in inventario.items():
        total +=(item['precio'] * item["cantidad"])
    print(f" el valor total del inventario es {total}")
    return total

        


agregar_producto(inventario,"pera",2.00,30)
actualizar_producto(inventario,"platano",4)
mostrar_producto_especifico(inventario,"manzana")
total = calcular_valor_total(inventario)