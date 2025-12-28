""" Gestor de Contactos:
Descripción: Crea un programa que permita gestionar
 una lista de contactos. Puedes agregar, eliminar, buscar y mostrar contactos.
Conceptos: Uso de listas, funciones para cada operación, condicionales para el flujo del programa. """

def añadir_contactos(lista,contactos):
    if contactos in lista:
        print(f"el contacto {contactos} ya esta en la lista")
    else:
        lista.append(contactos)

def eliminar_contactos(lista,eliminado):
    if eliminado in lista:
        lista.remove(eliminado)
        print(f" contacto {eliminado} ha sido eñiminado de la agenda")
    else:
        print(f"el contact {eliminado} no esta en la agenda")

def mostrar_contactos(lista):
        print(lista)

    

def funcion_principal():
    lista = []
    contactos = ""
    print("dada las siguientes oopciones escoja la que mejor le convenga\n")
    print("1: añadir contactos a la lista")
    print("\n 2: eliminar contacto de la lista")
    print("\n 3: buscar y mostrar contacto")
    print("\n 4: salir del programa ")
    while True:
        try:
            opcion = int(input("\ningrese la opcion que deseada:"))
            if opcion > 4 or opcion < 1:
                print("el numero ingresado no es valido vuelva a intentarlo")
            elif opcion == 1:
                contactos = input("\n escriba un contacto:")
                añadir_contactos(lista,contactos)
            elif opcion == 2:
                eliminado = input("nombre el contacto que desea eliminar :")
                eliminar_contactos(lista,eliminado)
            elif opcion == 3:
                if contactos in lista:
                    mostrar_contactos(lista)
                   
                else:
                    print("la agenda esta vacia no hay contactos que mostrar")
                    continue
            elif opcion == 4:
                print("muchas gracias, buen dia")
                print("fin del programa")
                break
        except ValueError:
           
                print("el caracter ingresado no es valido,vuelve a intentarlo")
                
        continue

lista_contactos = funcion_principal()

    