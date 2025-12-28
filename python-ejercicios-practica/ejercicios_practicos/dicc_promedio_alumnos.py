"""1.Crear un diccionario que almacene estudiantes
como claves y dentro de cada estudiante, otro diccionario que contenga
las materias y sus respectivas calificaciones.

2.	Agregar una nueva materia con su calificación a un estudiante existente.
3.	Actualizar la calificación de una materia para un estudiante específico.
4.	Calcular el promedio de calificaciones de un estudiante.
5.	Identificar al estudiante con el promedio más alto.
"""
alumnos = {
    'Ana': {'Matematicas': 8, 'Historia': 9, 'Ciencias': 7},
    'Carlos': {'Matematicas': 6, 'Historia': 7, 'Ciencias': 8},
    'Luis': {'Matematicas': 9, 'Historia': 8, 'Ciencias': 9},
    'María': {'Matematicas': 7, 'Historia': 6, 'Ciencias': 8}
}

def agregar_materia(alumnos,estudiante,materia,calificacion):# agregamos la materia y su calificacion
    if estudiante in alumnos:
        alumnos[estudiante][materia] = calificacion
        print(f"materia {materia} agregada con una  calificacion de {calificacion}")
    else:
        print("el estudiante no se encuentra en la clase")

def mostrar_alumnos(alumnos):
    for nombre,detalles in alumnos.items():
        print(f"nombre: {nombre}\n")
        for asignatura,calificacion in detalles.items():
            print(f"asignatura: {asignatura}")
            print(f" calificacion: {calificacion}")
            
        
            
def actualizar_calificacion(alumnos,estudiante,materia,calificacion):
    if estudiante in alumnos and materia in alumnos[estudiante]:
        alumnos[estudiante][materia] = calificacion
        print(f"calificacion actualizada a {calificacion}")
    else:
        print("estudiante o materia no encontrados")

def calcular_promedio_d_un_estudiante(alumnos,estudiante):
    if estudiante in alumnos:
        valores_materia = sum(alumnos[estudiante].values())
        promedio = valores_materia/len(alumnos[estudiante])
        print(f" el promedio del alumno {estudiante} es {promedio:.2f}")
    else:
        print("no se encontro ningun valor para su busqueda")

def promedio_mas_alto(alumnos):
    promedios = {}
    for estudiante,materia in alumnos.items():
        suma_calificaciones = sum(alumnos[estudiante].values())
        promedio_calif = suma_calificaciones / len(materia)
        promedios[estudiante] = promedio_calif
    mayor = max(promedios,key = lambda estudiante: promedios[estudiante])
    
    print(f" el estudiante con un promedio mayor es {mayor} con  {promedios[mayor]:.2f}")

def principal():
    mostrar_alumnos(alumnos)
    print("\n dada las siguientes opciones escoja una\n")
    while True:
        print("1: agregar nueva materia")
        print("2: actualizar calificacion")
        print("3: calcular promedio de un estudiante")
        print("4: identificar el estudiante con el valor mas alto")
        print("5: mostrar calificacion")
        print("6: salir")
        opcion = input("ingrese una opcion :")
        if opcion == "1":
            estudiante = input("ingrese un estudiante :")
            if estudiante not in alumnos:
                print("el estudiante no se encuentra")
                continue
            else:
                materia = input("ingrese una materia :")
                calificacion = int(input("ingrese la calificacion :"))
                agregar_materia(alumnos,estudiante,materia,calificacion)
        elif opcion == "2":
            estudiante = input("ingrese un estudiante :")
            materia = input("ingrese una materia :")
            calificacion = int(input("ingrese la nueva calificacion :"))
            actualizar_calificacion(alumnos,estudiante,materia,calificacion)
        elif opcion == "3":
            estudiante = input("ingrese un estudiante :")
            calcular_promedio_d_un_estudiante(alumnos,estudiante)
        elif opcion == "4":
            promedio_mas_alto(alumnos)
        if opcion == "5":
            mostrar_alumnos(alumnos)
           
        elif opcion == "6":
            break
        else:
            print("la opcion indicada no existe,vuelva a intentarlo")


principal()