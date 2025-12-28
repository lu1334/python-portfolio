""" REGISTRO DE VENTAS:
Tienes una tienda y deseas realizar un seguimiento de las ventas diarias
de tus productos. Cada producto tiene un nombre y una cantidad
vendida. Implementa un programa en Python que utilice un diccionario
para almacenar la información de las ventas. El programa debe permitir
registrar las ventas de productos, actualizar la cantidad vendida de un
producto existente y calcular el total de ventas diarias.
 """

ventas = {}

def agregar_productos(producto,cantidad):
    if producto not in ventas:
        ventas[producto] = cantidad
       
    else:
        ventas[producto] += cantidad
    print(ventas)
def actualizar_ventas(ventas,producto,cantidad,vendido):
    if producto in ventas:
        ventas[producto] -= vendido
    print(ventas)
def valor_total(ventas):
    suma = 0
    for _,valor in ventas.items():
        suma += valor
    print("valor total", suma)
def mostrar_dicc(ventas):
    for clave,valor in ventas.items():
        print(f"producto: {clave}")
        print(f" cantidad : {valor}")
agregar_productos('platano',10)
mostrar_dicc(ventas)

vendidos = 4
actualizar_ventas(ventas,'platano',10,vendidos)
agregar_productos('coco',10)
valor_total(ventas)
