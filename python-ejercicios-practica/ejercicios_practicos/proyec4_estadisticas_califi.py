""" Proyecto 4: Estadísticas de Calificaciones
Descripción: Un profesor quiere registrar las calificaciones
de sus estudiantes y obtener la nota más alta, la más baja y el promedio.
Usa un array para almacenar las calificaciones de los estudiantes.
Datos: Las calificaciones son: [85, 78, 92, 88, 76, 95, 89, 74].
 """
import numpy as np

calificaciones = np.array([85, 78, 92, 88, 76, 95, 89, 74])
print(f"calificaciones {calificaciones}")

mas_alta = np.max(calificaciones)
print(f"la nota mas alta ha sido de '{mas_alta}'  puntos")

mas_baja = np.min(calificaciones)
print(f"la nota mas baja ha sido de '{mas_baja}'  puntos")

promedio = np.mean(calificaciones)
print(f"el promedio ha sido de {promedio:.1f}")