""" Ejercicio: Gestión de Inventario de Librería 📚

Imagina que trabajas en una librería y necesitas llevar un control del inventario de libros.
 Crea un programa que permita lo siguiente:

	1.	Añadir libros al inventario: Cada libro tiene un título, autor
    , cantidad disponible y precio por unidad.
	2.	Actualizar el inventario: Si ya existe el libro,
      el programa debe permitir actualizar la cantidad disponible.
	3.	Eliminar libros del inventario: Si un libro ya no está disponible (cantidad = 0),
      debería poder eliminarse del inventario.
	4.	Consultar el valor total del inventario: Calcula el valor total de todos los libros en el inventario.

Para este ejercicio, el inventario puede representarse como un diccionario,
 donde la clave sea el título del libro y el valor otro diccionario con los detalles (autor, cantidad y precio).
 """
inventario = {
    "La Odisea": {
        "autor": "Homero",
        "cantidad": 5,
        "precio": 10.50
    },
    "Cien Años de Soledad": {
        "autor": "Gabriel García Márquez",
        "cantidad": 3,
        "precio": 15.75
    },
    "1984": {
        "autor": "George Orwell",
        "cantidad": 7,
        "precio": 12.90
    },
    "Orgullo y Prejuicio": {
        "autor": "Jane Austen",
        "cantidad": 2,
        "precio": 9.99
    },
    "El Principito": {
        "autor": "Antoine de Saint-Exupéry",
        "cantidad": 4,
        "precio": 8.50
    }
}
def decorador(funcion):
    def envoltura(*args,**kwargs):
        print(f"===={funcion.__name__}====")
        funcion(*args,**kwargs)
        print(f"funcion {funcion.__name__} ejecutada")
    return envoltura
@decorador
def mostrar_inventario(inventario):
    for titulo,item in inventario.items():
        print(f"titulo: {titulo}\ncantidad: {item['cantidad']}\nprecio: {item['precio']}")
        print("")
@decorador
def agregar_libro(inventario,libro,autor,cantidad,precio):
    inventario.setdefault(libro,{'autor':autor,'cantidad':cantidad,'precio':precio})
   
@decorador   
def actualizar_cantidad(inventario,libro,cantidad):
    if libro in inventario:
        inventario[libro]['cantidad'] += cantidad
    else:
        print(f"el libro {libro} no se encuentra en el inventario")
@decorador
def vender_libro(inventario,libro,nueva_cantidad):
    if libro in inventario and inventario[libro]['cantidad']> 0 and inventario[libro]['cantidad'] >= nueva_cantidad:
        inventario[libro]['cantidad'] -= nueva_cantidad
        print(f"se han vendido {nueva_cantidad} del libro: '{libro}' actualmente quedan: {inventario[libro]['cantidad']} unidades  ")
        if inventario[libro]['cantidad']== 0: # vender el libro
            del inventario[libro]
            print(f"ya no quedan unidades del libro {libro} ")
        else:
            print(f"libros '{libro}' disponibles : {inventario[libro]['cantidad']}")
    elif nueva_cantidad > inventario[libro]['cantidad']:
        print(f" lo sentimos solo quedan {inventario[libro]['cantidad']} en el inventario")
   
@decorador
def calcular_inventario(inventario):
    total_inventario = 0
    for _,item in inventario.items():
        total_inventario += item['cantidad'] * item['precio']
    print(f" el valor total del inventario es: {total_inventario} euros")

@decorador
def funcion_principal():
    while True:
        print("\nINVENTARIO BIBLIOTECA\n")
        print("1- mostrar inventario\n2- agregar libro\n3- actualizar cantidad\n4- vender libro")
        print("5- calcular valor total del inventario\n6- salir del programa")
        try:
            opcion = int(input("ingrese la opcion deseada : "))
            if opcion <0 or opcion > 6:
                print("el numero introducido no es el correcto")
                continue
        except ValueError:
            print("no se aceptan caracteres, vuelva a intentarlo")
            continue
        if opcion == 1:
            mostrar_inventario(inventario)
        elif opcion == 2:
            libro = input("ingrese el titulo del libro que desea:").lower().strip()
            autor = input("ingre nombre del autor:").lower().strip()
            cantidad = int(input("ingrese la cantidad :"))
            precio = float(input("ingrese el precio para el libro :"))
            if libro not in inventario:
                agregar_libro(inventario,libro,autor,cantidad,precio)
                print(f"libro {libro} añadido a la biblioteca")

            else: 
                print(f"el libro {libro} ya se enuentra en la biblioteca")
        elif opcion == 3:
            libro = input("ingrese el nombre del libro : ").lower().strip()
            if libro not in inventario:
                print(f"lo sentimos el libro {libro} no esta disponible en estos momentos")
            else:
                cantidad = int(input("ingrese la cantidad a la que desea actualizar : "))
                actualizar_cantidad(inventario,libro,cantidad)
                print(f"cantidad actualizada a : {inventario[libro]['cantidad']}")
        elif opcion == 4:
            libro = input(" ingrese el nombre del libro :").lower().strip()
            if libro not in inventario:
                print(f"el libro {libro} no se encuentra en el inventario")
            else:
                libro_venta = int(input("ingrese la cantidad de libros a vender :"))
                vender_libro(inventario,libro,libro_venta)
        elif opcion == 5:
            calcular_inventario(inventario)
            

funcion_principal()