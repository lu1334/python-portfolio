""" Proyecto 2: Control de Temperaturas Diarias
Descripción: Un programa que registre las temperaturas diarias
 de una semana (7 días). El array debe contener las temperaturas y,
al final, se deben calcular la temperatura máxima, mínima y promedio.
Datos: Las temperaturas de la semana son: [22.5, 21.0, 23.8, 20.9, 19.5, 24.3, 21.8].
 """

import numpy as np

array = np.array([22.5, 21.0, 23.8, 20.9, 19.5, 24.3, 21.8])
array_max = np.max(array)
print(f"la temperatura maxima es {array_max}")
array_minimas = np.min(array)
print(f"la temperatura minima es {array_minimas}")

promedio_temp = np.mean(array)
print(f"el promedio de la temperatura es {promedio_temp:.2f}")

