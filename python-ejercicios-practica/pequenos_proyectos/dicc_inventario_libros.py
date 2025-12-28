""" Objetivo: Gestiona el inventario de una biblioteca:

Agregar libros con detalles como título, autor, año de publicación, y cantidad disponible.
Eliminar libros del inventario.
Buscar libros por título.
Mostrar todos los libros disponibles. """

def agregar_inventario(inventario,titulo,año,cantidad): # 1
    if titulo in inventario:
        inventario[titulo] += {"año":año,"cantidad": cantidad}
    
        mostrar_inventario(inventario)
    else:                                        
        inventario[titulo] = {"año":año,"cantidad": cantidad}
        print(f"titulo {titulo} añadido al inventario")
        print(inventario)
    mostrar_inventario(inventario,titulo)                           
    
def eliminar_titulo(inventario,titulo): # 2
    if titulo in inventario:
        del inventario[titulo]
        print(f"titulo {titulo} eliminando del inventario")
    else:
        print(f"el titulo {titulo} no se encuentra en el inventario")
    mostrar_inventario(inventario,titulo)

def cambiar_cantidad(inventario,titulo,cantidad): # 2.1
   
        if titulo in inventario:
            inventario[titulo]['cantidad']= cantidad # tengo que corregir este error
        else:
            print("el titulo no se encuentra en el inventario")
    
    

def mostrar_inventario(inventario,titulo): # 3
    for titulo,valores in inventario.items():
        print(f"titulo: {titulo} ")
        print(f" año :{valores['año']}")
        print(f" cantidad : {valores['cantidad']}")
        print("")
    
def buscar_libros(inventario,titulo): # 4
    if titulo in inventario:
        print(f"libro con el titulo {titulo}{inventario[titulo]} encontrado")
    else:
        print(f"no se ha encontrado el titulo {titulo} en la libreria")

def principal():
    inventario = {}
    print("\nLIBRERIA POLLENCA\n")
    print("escoja una de la siguientes opciones :")
    print("1: agregar libro")
    print("2: eliminar libro")
    print("3: mostrar inventario")
    print("4: buscar libro por titulo")
    print("5: salir")

    while True:
        try:
            opciones = int(input("ingrese una opcion :"))
            if opciones < 1 or opciones > 5:
                print(" numero no valido vuelva a  intentarlo")
        except ValueError:
            print("no se aceptan caracteres vuelva a intentarlo")
            continue

    
        if opciones == 1:
            titulo = input("ingrese un titulo :").lower().strip()
            año = int(input("ingrese el año del libro : "))
            cantidad = int(input("ingrese la cantidad de libros que desea agregar :"))
            agregar_inventario(inventario,titulo,año,cantidad)
        if opciones == 2:
            print("\nde las siguientes opciones escoja una :")
            print("1: eliminar libro ")
            print("2: cambiar a una cantidad especifica de libros segun titulo")
            opcion = int(input("\nescoja una opcion :"))
            try:
                if opcion == 1:
                    eliminar = input("ingresa el titulo que deseas eliminar :")
                    eliminar_titulo(inventario,eliminar)
                elif opcion == 2:
                     titulo = input(" ingrese el titulo del libro :").lower().strip()
                     cant = int(input("ingrese la cantidad a la que desea cambiar :"))
                     cambiar_cantidad(inventario,titulo,cant)
                     mostrar_inventario(inventario,titulo)
            except ValueError:
                print("no se aceptan caracteres vuelva a intentarlo")
                continue
        if opciones == 3:
            mostrar_inventario(inventario,titulo)

        if opciones == 4:
            buscar = input("ingrese el titulo que desea buscar :").lower().strip()
            buscar_libros(inventario,buscar)

        if opciones == 5:
            print(" gracias por visitar nuestra biblioteca")
            break
                    


principal()
        
            


                