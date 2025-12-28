""" ADMINISTRACION DE PROYECTOS:
Eres un gerente de proyectos y necesitas un programa para administrar
las tareas y responsabilidades de tu equipo. Cada tarea tiene un nombre,
una descripción y un responsable asignado. Implementa un programa en
Python que utilice un diccionario para almacenar la información de las
tareas. El programa debe permitir agregar nuevas tareas, asignar
responsables a las tareas existentes, actualizar las descripciones de las
tareas y mostrar la lista completa de tareas y responsables. """

proyectos = {}

proyectos['Tarea_1']= {'reponedor': 'sandy','cajero':'yude'}
for clave,valor in proyectos.items():
    print("tarea :",clave)
    for cargo,nombre in valor.items():
      print("cargo:", cargo)
      print("nombre:",nombre)
 

print(proyectos)