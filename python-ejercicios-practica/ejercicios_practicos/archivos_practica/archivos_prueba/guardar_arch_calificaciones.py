calificaciones = """ Ejercicio: Registro de Calificaciones de Estudiantes

Imagina que eres el profesor de una clase y quieres llevar un registr
o de las calificaciones de tus estudiantes en varias materias.

Instrucciones

	1.	Crear el diccionario de estudiantes:
	•	Crea un diccionario llamado calificaciones en el que cada 
    clave sea el nombre de un estudiante y el valor sea otro diccionario.
	•	Este diccionario interno debe tener como claves los nombres 
    de las materias (por ejemplo, "Matemáticas", "Historia", "Ciencias")
      y como valores las calificaciones correspondientes (entre 0 y 10).
Ejemplo de estructura: """

extructura = """ 2.	Operaciones a realizar:
	•	Agregar una nueva materia a un estudiante: Añade una nueva materia llamada "Inglés" con una calificación inicial de 8 para el estudiante "Luis".
	•	Actualizar la calificación de un estudiante: Cambia la calificación de "Historia" para el estudiante "Ana" a 9.
	•	Calcular el promedio de un estudiante: Calcula e imprime el promedio de todas las calificaciones de "Sofía".
	•	Mostrar la materia con la mejor calificación de un estudiante: Muestra la materia en la que "Luis" obtuvo la calificación más alta.
 """

with open("calificaciones.txt","w") as archivo:
    for calificacion in calificaciones:
        archivo.write(calificacion)

with open("calificaciones.txt","a") as archivo:
    archivo.write(extructura)
