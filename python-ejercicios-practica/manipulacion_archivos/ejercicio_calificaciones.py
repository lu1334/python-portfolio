try:

    with open("calificaciones.txt","r") as archivo:
        calf_archivo = archivo.read()
except FileNotFoundError:
    print("archivo  no encontrado")
else:
    print(f"archivo calificaciones", calf_archivo)
calificaciones = {
    "Ana": {"Matemáticas": 8, "Historia": 7, "Ciencias": 9},
    "Luis": {"Matemáticas": 5, "Historia": 6, "Ciencias": 8},
    "Sofía": {"Matemáticas": 10, "Historia": 9, "Ciencias": 10}
}

def decorador(funcion):
    def funcion_envoltura(*args,**kwargs):
        print("nueva actualizacion del listado 'calificaciones' \n")
        funcion(*args,**kwargs)
        print(f" la calificacion ha sido actualizada")
    return funcion_envoltura


def agregar_materia(calificaciones,estudiante,materia,calificacion):
    if estudiante in calificaciones:
        calificaciones[estudiante][materia] = calificacion
        mostrar_calificaciones(calificaciones)
    else:
        print(f"el estudiante {estudiante} nose encuentra en la lista")

def mostrar_calificaciones(calificaciones):
    for estudiantes,subdicc in calificaciones.items():
        print(f" nombre: {estudiantes}")
        for materia,calificacion in subdicc.items():
            print(f" materia: {materia}\ncalificacion: {calificacion}")
            print("")

@decorador
def actualizar_calificacion(calificaciones,estudiante,materia,calificacion):
    if estudiante in calificaciones and materia in calificaciones[estudiante]:
        calificaciones[estudiante][materia] = calificacion
        print(f"la materia('asignatura) {materia} ha sido aztualizada a {calificacion} puntos")
        mostrar_calificaciones(calificaciones)
    else:
        print(f" el estudiante {estudiante} o la materia {materia} no se encontraron")

def promedio_estudiante(calificaciones,estudiante):
    if estudiante in calificaciones:
        subdicc = calificaciones[estudiante]
        suma = sum(subdicc.values())
        promedio = suma / len(subdicc)
        print(f" el promedio de {estudiante}  es {promedio:.2f}")

def materia_mayor_d_estudiante(calificaciones,estudiante):
    if estudiante in calificaciones:
        asignatura = calificaciones[estudiante]
        asignatura_max = max(asignatura,key= asignatura.get)
        valor_max = asignatura[asignatura_max]
        print(f" el estudiante {estudiante},su asignatura mayor es {asignatura_max}, con {valor_max} calificacion")
 

agregar_materia(calificaciones,"Luis","ingles",8)
actualizar_calificacion(calificaciones,"Ana","Historia",9)
promedio = promedio_estudiante(calificaciones,"Ana")
materia_mayor_d_estudiante(calificaciones,"Ana")