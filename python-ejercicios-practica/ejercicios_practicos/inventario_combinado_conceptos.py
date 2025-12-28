"""1.	Crear un diccionario donde las claves sean los nombres de los proyectos, y los valores sean diccionarios que contienen empleados asignados como claves y las habilidades de esos empleados como valores (listas de habilidades).
	2.	Agregar un nuevo empleado a un proyecto específico con su conjunto de habilidades.
	3.	Actualizar las habilidades de un empleado
      ya asignado a un proyecto (puede agregar nuevas habilidades o modificar las existentes).
	4.	Buscar empleados por habilidad: Crea una función que,
      dada una habilidad específica, encuentre todos los empleados que la poseen en todos los proyectos.
	5.	Calcular el número total de habilidades por proyecto:
      Para cada proyecto, encuentra cuántas habilidades 
      diferentes tienen todos sus empleados combinados (sin repetir).
	6.	Identificar el proyecto con más habilidades en total: 
    Encuentra el proyecto que tiene la mayor cantidad de habilidades únicas combinadas entre todos """

proyectos = {
  'Proyecto_A': {
      'Juan': ['Python', 'SQL'],
      'María': ['HTML', 'CSS', 'JavaScript'],
      'Luis': ['Python', 'C++', 'Machine Learning']
  },
  'Proyecto_B': {
      'Clara': ['Java', 'SQL', 'Spring'],
      'Pedro': ['HTML', 'CSS', 'JavaScript'],
      'Ana': ['Python', 'Data Analysis', 'SQL']
  }
  }

def agregar_empleado(proyectos,proyecto,empleado,habilidades):
  proyectos[proyecto][empleado] = habilidades
  for proyecto,empleado in proyectos.items():
    print(f"PROYECTO : {proyecto}")
    print("")
    for nombr,habild in empleado.items():
      print(f"NOMBRE : {nombr}")
      print(f"HABILIDAD : {habild}")
def modificar_habilidades(proyectos,proyecto,empleado,habilidades):
    if proyecto in proyectos and empleado in proyectos[proyecto]:
      proyectos[proyecto][empleado].extend(habilidades)
    mostrar_dicc(proyectos)
  
def mostrar_dicc(proyectos):
  for proyecto,empleado in proyectos.items():
    print(f"PROYECTO : {proyecto}")
    print("")
    for nombr,habild in empleado.items():
      print(f"NOMBRE : {nombr}")
      print(f"HABILIDAD : {habild}")
 
def buscar_habilidad(proyectos,habilidad_buscada):
  lista_habilidad = []
  for proyecto,empleado in proyectos.items():
    for nomb,habilidad in empleado.items():
        if habilidad_buscada in habilidad:
            lista_habilidad.append(nomb)
  print(f"habilidad: {habilidad_buscada} \n empleados: {lista_habilidad}")

# Contar cuántas habilidades tiene cada empleado en cada proyecto
def numero_habilidades_por_empleado(proyectos):
    for proyecto, empleados in proyectos.items():
        print(f"\nEn el proyecto {proyecto}:")
        for nombre, habilidades in empleados.items():
            total_habilidades = len(habilidades)
            print(f"  - {nombre} tiene {total_habilidades} habilidades: {habilidades}")

# Llamamos a la función
numero_habilidades_por_empleado(proyectos)

lista_habilidades = ['Python','SQL','Java']
agregar_empleado(proyectos,'Proyecto_B','Sandy',lista_habilidades)

habilidades = ['Python','Django']
modificar_habilidades(proyectos,'Proyecto_B','Clara',habilidades)

buscar_habilidad(proyectos,'Python')

    
