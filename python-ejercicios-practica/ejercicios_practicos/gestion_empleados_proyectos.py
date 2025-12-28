""" Desafío: Gestión de Empleados y Proyectos

Tienes una empresa que maneja varios proyectos, y cada proyecto 
tiene varios empleados asignados con sus respectivas habilidades. Debes:

	1.	Crear un diccionario que almacene proyectos
      como claves y dentro de cada proyecto, 
      otro diccionario que almacene empleados como claves y una lista de habilidades como valor.

	2.	Implementar una función que permita agregar un nuevo proyecto o agregar empleados 
    a un proyecto existente.

	3.	Implementar una función que permita actualizar
     las habilidades de un empleado existente en un proyecto específico.

	4.	Implementar una función que calcule y devuelva la cantidad 
    total de habilidades que hay en todos los proyectos 
    (contando las habilidades de todos los empleados en todos los proyectos).
 """

proyectos = {
    'Proyecto_A': {
        'Juan': ['Python', 'SQL'],
        'María': ['HTML', 'CSS', 'JavaScript']
    },
    'Proyecto_B': {
        'Pedro': ['Java', 'SQL', 'Spring'],
        'Ana': ['Python', 'Data Analysis', 'SQL']
    }
}

def agregar_proyecto(proyectos,empleado,categoria,lista_proyecto):
    categoria = proyectos.setdefault(categoria,{})
    empleado_info = categoria.setdefault(empleado,[])
    empleado_info.extend(lista_proyecto)
    
def mostrar_proyecto(proyectos):
    for proyecto,empleados in proyectos.items():
        print(f"\nPROYECTO : {proyecto}")
        for nom_empleado,habilidades in empleados.items():
            print(f"NOMBRE: {nom_empleado}")
            print(f"HABILIDADES {habilidades}")

def actualizar_habilidades(proyectos,categoria,empleado,habilidades):
    if categoria in proyectos and empleado in proyectos[categoria]:
        proyectos[categoria][empleado].append(habilidades)
        mostrar_proyecto(proyectos)
    else:
        print(f"el proyecto {categoria} no existe ")

def calcular_total(proyectos):
   lista_habilidades = []
   for proyecto,nombres in proyectos.items():
       todos =  0
       for nombre,habilidades in nombres.items():
           todos = habilidades
           lista_habilidades.extend(todos)
   total = len(lista_habilidades)      
   print(f" el total de todas las habilidades juntas es {total}")

def habilidades_diferentes_unicas(proyectos):
    lista_todas_habil = []
    lista_diferentes = set()
   
    for proyecto,nombres in proyectos.items():
       todos =  0
       for nombre,habilidades in nombres.items():
           todos = habilidades
           lista_todas_habil.extend(todos)
           lista_diferentes.difference(lista_todas_habil)
  
    print(f"habilidades diferentes : {lista_diferentes} : {len(lista_diferentes)}")

        
   

lista_proyecto = ['Python','JV','django']
agregar_proyecto(proyectos,'Alain','Proyecto_H',lista_proyecto)

actualizar_habilidades(proyectos,'Proyecto_B','Pedro','Spring')

calcular_total(proyectos)

habilidades_diferentes_unicas(proyectos)
