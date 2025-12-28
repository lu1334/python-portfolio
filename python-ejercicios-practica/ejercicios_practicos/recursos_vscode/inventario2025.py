

def decorador(funcion):
    def envoltura(*arg,**kwarg):
        print(f"funcion {funcion.__name__} Ejecutandose...")
        resultado = funcion(*arg,**kwarg)
        print(f"funcion {funcion.__name__} 🦾EJECUTADA🚀")
        return resultado
    return envoltura
    


def buscar_tarea(lista,nombre):
    # for index,tarea in enumerate(lista):
    #     if nombre == index +1:
    #         return tarea
    # return None (profesor este lo deje asi comentado porque me acorde que el ejercicio pedia buscar por numero)
    #pero yo lo he hecho por el nombre pero quise que vieras que tambien podia haberlo hecho con indice
    for tarea in lista:
        if nombre == tarea['tarea']:
            return tarea
    return None


def añadir_tarea(lista,nombre,descripcion,estado = False):
    if buscar_tarea(lista,nombre):
        print(f"la tarea {nombre} ya se encuentra en la lista")
        return
    tarea = {'tarea':nombre,'descripcion':descripcion,'estado':describir_estado(estado)}
    lista.append(tarea)
    print(f"tarea {nombre} añadida con exito")
    

def describir_estado(estado):
    return "completado" if estado else "pendiente"

def completar_tarea(lista,nombre):
    tarea = buscar_tarea(lista,nombre)
    if not tarea:
        return
    tarea['estado'] = describir_estado(True)
@decorador        
def mostrar_tarea(lista):
    if lista:
        for tarea in lista:
            print(f" nombre: {tarea['tarea']}")
            print(f"descripcion {tarea['descripcion']}")
            print(f"estado {tarea['estado']}")
            print("-"*30)
    else:
        print("En estos momentos no hay tareas para mostrar")
       
def eliminar_tarea(lista,nombre):
    tarea = buscar_tarea(lista,nombre)
    if tarea:
        lista.remove(tarea)
        print(f"tarea {nombre} eliminada con exito \n")
        return
    print(f"la tarea {nombre} no ha sido encontrada \n")
        


    


lista = []
añadir_tarea(lista,'ejercicio','correr',False)
añadir_tarea(lista,'bailar','salsa',False)

completar_tarea(lista,1)


mostrar_tarea(lista)

eliminar_tarea(lista,'ejercicio')

mostrar_tarea(lista)