archivo_clases = """ 	1.	Crea una clase Empleado:
	•	La clase Empleado debe tener los siguientes atributos:
	•	nombre (str): El nombre del empleado.
	•	edad (int): La edad del empleado.
	•	puesto (str): El puesto que ocupa en la empresa.
	•	salario (float): El salario del empleado.
	2.	Métodos de la clase Empleado:
	•	mostrar_informacion(): Este método imprime toda la información del empleado
      (nombre, edad, puesto y salario).
	•	incrementar_salario(porcentaje): Este método recibe un 
    porcentaje y aumenta el salario del empleado en base a ese porcentaje.
	3.	Crea una clase Empresa:
	•	La clase Empresa debe tener un atributo empleados, que será una lista de empleados.
	4.	Métodos de la clase Empresa:
	•	agregar_empleado(empleado): Este método agrega un nuevo empleado a la lista empleados.
	•	mostrar_todos_empleados(): Este método muestra 
    la información de todos los empleados de la empresa llamando al método mostrar_informacion() 
    de cada empleado.
	•	aumentar_salarios(porcentaje): Este método aumenta el 
    salario de todos los empleados en el porcentaje especificado.
 """
with open("archivo_clases.txt","w") as archivo:
    for arch_class in archivo_clases:
        archivo.write(arch_class)
