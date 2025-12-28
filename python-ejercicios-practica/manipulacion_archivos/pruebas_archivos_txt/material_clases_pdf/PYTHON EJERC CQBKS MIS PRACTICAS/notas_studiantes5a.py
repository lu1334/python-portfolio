 
"""Supongamos que tienes un conjunto de calificaciones de un grupo de estudiantes en un curso.
 Cada estudiante tiene cuatro calificaciones: dos exámenes, un trabajo final y una participación en clase.
Quieres calcular la nota final de cada estudiante,
donde los exámenes valen un 30% cada uno, el trabajo final vale un 30%
y la participación en clase vale un 10%. Para ello, 
puedes usar NumPy para crear un array de 4 columnas y n filas,
 donde n es el número de estudiantes. Cada columna representa una de las calificaciones
y cada fila representa un estudiante. Luego, puedes usar operaciones de NumPy 
para calcular la nota final de cada estudiante y almacenarla en un nuevo array de una sola"""


import numpy as np

# calificaciones de los estudiantes / input 
calificaciones = np.array([
    [8, 7, 9, 10],
    [6, 8, 7, 9],
    [9, 9, 8, 8],
    [7, 6, 6, 7],
    [10, 9, 10, 10]
])

pesos = np.array([0.3, 0.3, 0.3, 0.1])# creamos un array con los 'pesos(porcientos)

nota_final = np.sum(calificaciones * pesos,axis = 1)
nota_final = np.array(nota_final)
print(f"\narray de notas : {nota_final}\n")
print("\nla nota final de los estudiantes es:\t")
for i in range(5):
    estudiantes = f"estudiantes_{i+1}"
    print(f"\n{estudiantes}: {nota_final[i]:.2f}")
    print("")