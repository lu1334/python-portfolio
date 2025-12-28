""" 1.	Agregar una nueva tarea:
	•	Solicita al usuario que ingrese la descripción de la tarea.
	•	Abre el archivo tareas.txt en modo de adición y escribe la nueva tarea en una nueva línea.
	2.	Ver las tareas pendientes:
	•	Abre el archivo tareas.txt en modo de lectura.
	•	Lee y muestra todas las tareas en pantalla.
	•	Si el archivo no existe o está vacío, informa al usuario que no hay tareas pendientes.
	3.	Eliminar todas las tareas:
	•	Abre el archivo tareas.txt en modo de escritura, lo que vaciará su contenido.
	•	Informa al usuario que todas las tareas han sido eliminadas.
	4.	Menú de opciones:
     """
import os
def decorador(funcion):
    def envoltura(*args,**kwargs):
        print(f"==== {funcion.__name__} =====")
        funcion(*args,**kwargs)
        print(f"FUNCION==== {funcion.__name__} =====EJECUTADA")
    return envoltura
@decorador
def crear_archivo(archivo,texto):
    try:
        with open(archivo,"w") as file:
            file.write(texto)
            print(f"archivo {archivo} creado con exito")
    except FileNotFoundError:
        print("archivo no encontrado")
@decorador
def leer_archivo_tarea(archivo):
    try:
        with open(archivo,"r") as file:
            leer_archivo = file.read()
    except FileNotFoundError:
        print("archivo no encontrado")
    else:
        print(leer_archivo)
@decorador
def añadir_tareas(archivo,nueva_tarea):
    try:
        with open(archivo,"a") as file:
            file.write(nueva_tarea)
    except FileNotFoundError:
        print("archivo no encontrado")
@decorador
def borrar_texto(archivo):
    try:
        with open(archivo,"w") as file:
            file.write("")
            print("tareas borradas")
    except FileNotFoundError:
        print("archivo no encontrado")

def borrar_archivo(archivo):
    try:
        os.path.exists(archivo)
    except FileNotFoundError:
        print("archivo no encontrado")
    else:
        os.remove(archivo)
        print(f"archivo {archivo} eliminado")
     


def funcion_principal():
    archivo = None
    while True:
        print("===menu de opciones=====")
        print("1 - crear tareas\n2 - leer tareas\n3 - añadir tareas\n4 - borrar tareas \n 5 - borrar archivo\n6 - salir del programa")
        try:
            opciones = int(input("ingrese una de las siguientes opciones : "))
            if opciones <1 or opciones > 6:
                print("opcion no validad")
                continue
        except ValueError:
            print("no se aceptan caracteres")
            continue
        if opciones == 1:
            archivo = input("escribe un nombre para el archivo :").lower().strip()
            texto = input("ingrese un texto :").lower().strip()
            crear_archivo(archivo,texto)
        elif opciones == 2:
            if archivo:
                leer_archivo_tarea(archivo)
            else:
                print("Primero debe crear un archivo.")
           
        elif opciones == 3:
            archivo = input("ingrese el nombre del archivo:")
            if archivo:
                tarea = input("añada una tarea :").lower().strip()
                añadir_tareas(archivo,tarea)
            else:
                print(" el archivo no se encuentra, primero debe crear un archivo")
            print(f"tareas '{tarea}' añadida")

        elif opciones == 4:
            if archivo:
                borrar_texto(archivo)
                print("archivo borrado")
            else:
                print("el archivo no existe")
        elif opciones == 5:
            archivo = input("ingrese nombre del archivo que desea borrar : ").lower().strip()
            if archivo:
                borrar_archivo(archivo)
            else:
                print(f" archivo {archivo} no encontrado")
        elif opciones == 6:
            print("fin del programa")
            break

funcion_principal()