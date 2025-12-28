archivo_ejercicio = """1.	Descripción: Imagina que estás creando una aplicación 
para llevar un registro de tareas pendientes. Cada tarea debe guardarse en un archivo llamado tareas.txt.
	2.	Instrucciones:
	•	Crea un programa que permita al usuario:
	•	Agregar una nueva tarea: Pedir al usuario una 
        descripción de la tarea y guardarla en el archivo tareas.txt.
	•	Ver las tareas pendientes: Leer y mostrar todas las tareas guardadas en el archivo.
	•	Eliminar todas las tareas: Vaciar el archivo tareas.txt cuando el usuario lo indique."""
with open("archivo_ejercicio.txt","w") as archivo:
    for datos in archivo_ejercicio:
        archivo.write(datos)
with open("archivo_ejercicio.txt","r") as archivo:
    ejercicio_muestra = archivo.read()
    print(f"\n{ejercicio_muestra}")

def decorador(funcion):
    def envoltura(*args):
        print(f"===={funcion.__name__}===")
        funcion(*args)
        print(f"======fin de la ejecucion del archivo========")
    return envoltura
@decorador
def escribir_archivo_tareas(tareas):
    with open("tareas.txt","w")as archivo:
        for datos_tarea in tareas:
            archivo.write(datos_tarea)
        print(f"archivo {tareas} creado")
@decorador
def leer_archivo_tareas(tareas):
    try:
        with open("tareas.txt", "r")as archivo:
            leer = archivo.read()
    except FileNotFoundError:
            print("archivo 'tareas.txt, no encontrado")
    else:
        print(f"{leer} :\n{tareas}")

@decorador
def agregar_tareas_archivo(tareas):
    with open("archivo_ejercicio.txt","a") as archivo:
        archivo.write()
@decorador
def eliminar_tareas_archivo(tareas):
    try:
        with open("archivo_ejercicio.txt","w") as archivo:
            for _, in tareas:
                archivo.write("")
    except FileNotFoundError:
        print(f"archivo {tareas} no encontrado")
    else:
        print(f"archivo {tareas} eliminado")

def funcion_principal():
    while True:
        opcion = ""
        print("menu usuario")
        print("1 - crear un archivo")
        print("2 - leer tareas")
        print("3 - escribir tareas")
        print("4 - eliminar tareas")
        print("5 - salir")

        try:
            opcion = int(input("ingrese una opcion de las siguientes opciones:"))
        except ValueError:
            print("no se aceptan caracteres")
        else:

            if opcion == 1:
                archivo_tarea = input("ingrese el nombre del archivo que desea crear:").title()
                escribir_archivo_tareas(archivo_tarea)
                print(f"archivo {archivo_tarea} creado ")
            elif opcion == 2:
                nombre_archivo = input("ingrese el nombre del archivo")
                leer_archivo_tareas(nombre_archivo)
            elif opcion == 3:
                archivo_tarea = input("escribe las tareas que deseas agregar a la lista:").lower().strip()
                agregar_tareas_archivo(archivo_tarea)
            elif opcion == 4:
                archivo_eliminar = input("ingrese el nombre del archivo que desea eliminar")
                eliminar_tareas_archivo(archivo_tarea)
                print(f"tareas eliminadas de {archivo_tarea} ")
            else:
                print(" gracias")
                break
        
            
            
            
funcion_principal()