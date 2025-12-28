""" Proyecto 2: Control de Temperaturas Diarias
Descripción: Un programa que registre las temperaturas
 diarias de una semana (7 días). El array debe contener las temperaturas y
 al final, se deben calcular la temperatura máxima, mínima y promedio.
Datos: Las temperaturas de la semana son: [22.5, 21.0, 23.8, 20.9, 19.5, 24.3, 21.8 """

import numpy as np

array = np.array([22.5, 21.0, 23.8, 20.9, 19.5, 24.3, 21.8])

tem_max = np.max(array)
tem_min = np.min(array)
promedio = np.mean(array)
print(f" las temperaturas maximas de la semana son {tem_max}")
print(f" las temperaturas minimas de la semana son {tem_min}")
print(f" las temperaturas promedio fueron de {promedio:.2f}")
