"""1 :Agregar tareas: Permite al usuario añadir tareas a una lista.

2 :Eliminar tareas: Permite al usuario eliminar una tarea específica de la lista.

3 :Marcar tareas como completadas: Permite al usuario marcar una tarea como completada.

4: Mostrar tareas: Muestra todas las tareas pendientes y completadas.

5:Guardar y cargar tareas: Permite guardar la lista de tareas 
en un archivo y cargarla cuando se reinicie el programa."""

def agregar_tareas(lista,tareas):
    lista.append(tareas)

def eliminar_tareas(lista,tareas):
    lista.remove(tareas)

def mostrar_tareas(lista):
    print(lista)

def funcion_principal():
    lista = []

    print("dada la siguientes opciones escoja una \n ")
    print("1: agregar tareas al inventario")
    print("2: eliminar tarea del inventario")
    print("3: mostrar la lista de tareas")
    print("4: fin del programa")

   
    while True:
        try:
            opcion = int(input("seleccione una opcion:"))
        except ValueError:
            print("la tarea debe de ser un numero")
            continue
            

        if opcion == 1:
            tarea = input("ingrese una tarea: ")
            agregar_tareas(lista,tarea)
            print(f"{tarea} agregada a la lista")
        elif opcion == 2:
            if tarea not in lista:
                print("no hay tareas para eliminar,ingrese alguna tarea")
                tarea = input("ingrese una tarea:\t ")
            else:
                eliminar_tareas(lista,tarea)
                print(f"{tarea} eliminada de la lista")
        elif opcion ==3:
            mostrar_tareas(lista)
        elif opcion == 4:
            print("fin del ejercicio")
            break
        



inventario = funcion_principal()



