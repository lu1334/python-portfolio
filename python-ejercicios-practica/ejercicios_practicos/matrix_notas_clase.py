""" Ejercicio 3: Procesamiento de Matriz de Notas
Descripción: En una clase de 5 estudiantes, se registran las notas de 4 exámenes. Debes:

Almacenar las notas en un array de 5x4.
Calcular el promedio de cada estudiante.
Identificar al estudiante con la mejor nota en cada examen.
Filtrar y mostrar las notas que están por debajo de 50.
 """
import numpy as np

notas = np.array([
    [70, 80, 90, 85],  # Estudiante 1
    [60, 75, 85, 80],  # Estudiante 2
    [55, 65, 70, 75],  # Estudiante 3
    [90, 95, 92, 88],  # Estudiante 4
    [80, 85, 87, 83]   # Estudiante 5
])
promedio_estudiantes = np.mean(notas,axis = 1)
notas_menos_d_50 = notas[notas < 50]

for i in range(5):
    estudiante = f"estudiante_{i +1}"
    indice_nota = np.argmax(notas[i])
    mejor_nota = notas[i][indice_nota]
    print(f"\nel  {estudiante} tiene un promedio de {promedio_estudiantes[i]}")
    print(f"\nel estudiante con la mayor nota por examen es : {estudiante} con {mejor_nota} de nota en el examen {indice_nota}\n")
print(f"notas menores de 50 : {notas_menos_d_50}")