""" Proyecto 1: Contactos Telefónicos
Objetivo: Crea una agenda de contactos telefónicos que permita:

Agregar un contacto (nombre, teléfono).
Eliminar un contacto por nombre.
Mostrar todos los contactos almacenados.
Buscar un contacto por nombre.
 """

def agregar_contacto(dicc,nombre,telefono):
    dicc[nombre] = telefono
   

def eliminar_contacto(dicc,nombre):
    del dicc[nombre]

def mostrar_contactos(dicc,contactos):
    for contactos in dicc.items():
        print(contactos)
         
def editar_nombre(dicc,nombre,nuevo):
    dicc[nuevo] = dicc[nombre]
    del dicc[nombre]
    return dicc[nuevo]

def editar_numero(dicc,nombre,numero):
    dicc[nombre]= numero
    

def funcion_principal():
    dicc = {}
    print("\n1: Agregar contactos :")
    print("2: Eliminar contactos :")
    print("3: Mostrar todos los contactos :")
    print(" 4: Buscar un contacto por nombre :")
    print("5: salir")
    while True:
        try:
            opciones = int(input("\n escoja una de las siguientes opciones : "))
            if opciones < 1 or opciones > 5:
                print(" el numero ingresado no es valido")
                continue
        except ValueError:
            print("no se aceptan caracteres vuelva a intentarlo")
            continue
        if opciones == 1:
            contactos = input("ingrese un contacto a la agenda :")
            if contactos not in dicc:
                telefono = input("agregue numero de telefono :\n ")
                if len(telefono) < 2 or len(telefono)> 2:
                    print("el numero de telefono debe contener 9 digitos")
                 
                else:
                    agregar_contacto(dicc,contactos,telefono)
                    print(f"contacto {contactos} agregado a la lista")
            else:
                print(f"El contacto {contactos} ya existe vuelva a intentarlo")
        if opciones == 2:
                eliminar = input("ingrese el contacto que desea eliminar :")
                if eliminar in dicc:
                    eliminar_contacto(dicc,eliminar)
                    print(f"el contacto {eliminar} ha sido eliminado ")
                else:
                    print("El contacto ingresado no se encuentra en la lista")
        if opciones == 3:
            if dicc:
                mostrar_contactos(dicc,contactos)
            else:
                print(" su agenda esta vacia,ingrese algun contacto")
        if opciones == 4:
            buscar = input("ingrese el contacto que desea buscar :")
            if buscar in dicc:
                print("elija una de las siguientes opciones")
                print("1: eliminar contactos")
                print("2: editar nombre")
                print("3: editar numero de telefono")
                opcion = int(input("escoja una opcion :"))
                if opcion ==1:
                    eliminar_contacto(dicc,buscar)
                if opcion ==2:
                    nuevo = input("ingrese el nuevo nombre : ")
                    dicc[nuevo] = editar_nombre(dicc,buscar,nuevo)
                    print(f"el nombre {buscar} ha sido cambiado por {nuevo}")
                if opcion ==3:
                    nuevo_num = input("ingrese el nuevo numero que desea cambiar")
                    editar_numero(dicc,buscar,nuevo_num)

            else:
               print(f"el contacto {buscar} nose encuentra en la lista")
        if opciones == 5:
            print("gracias por participar ")
            break
            
funcion_principal()

