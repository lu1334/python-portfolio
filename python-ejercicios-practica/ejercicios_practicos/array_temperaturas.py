""" Ejercicio 1: Filtrado de Temperaturas Extremas
Descripción: Tienes un registro de temperaturas diarias de 3 ciudades durante 10 días. Debes:

Almacenar las temperaturas en un array de 3x10.
Calcular la temperatura máxima y mínima para cada ciudad.
Filtrar las temperaturas que estén por debajo de 20°C y por encima de 30°C (extremas) y mostrarlas. """
import numpy as np

temperaturas = np.array([
    [22.5, 25.3, 19.8, 30.2, 28.1, 23.7, 26.5, 27.3, 18.5, 29.2],  # Ciudad 1
    [21.3, 24.7, 20.9, 31.2, 29.8, 22.1, 25.6, 26.8, 19.2, 30.5],  # Ciudad 2
    [23.4, 26.1, 21.5, 29.9, 27.5, 24.9, 28.7, 30.1, 22.4, 31.0]   # Ciudad 3
])

temp_menos_20 = np.array(temperaturas[temperaturas < 20])# temperaturas menores de 20 grados
temp_mas_30 = np.array(temperaturas[temperaturas > 30])# temperaturas menores de 30 grados



ciudad1_indice = np.argmax(temperaturas[0,:]) # buscamos el indice maximo para la ciudad 1
ciudad1 = ciudad1_indice
temp_max_1 = temperaturas[0,:][ciudad1_indice]

indice_min = np.argmin(temperaturas[0,:]) # buscamos el indice minimo para la ciudad 1
ciudad1_min = indice_min
temp_min_1 = temperaturas[0,:][indice_min]


ciudad2_indice = np.argmax(temperaturas[1,:]) # buscamos el indice minimo para la ciudad 2
ciudad2 = ciudad2_indice
temp_max_2 = temperaturas[1,:][ciudad2_indice]

indice_min2 = np.argmin(temperaturas[1,:]) # buscamos el indice minimo para la ciudad 2
ciudad2_min = indice_min2
temp_min_2 = temperaturas[1,:][indice_min2]


ciudad3_indice = np.argmax(temperaturas[2,:])# buscamos el indice maximo para la ciudad 3
ciudad3 = ciudad3_indice
temp_max_3 = temperaturas[2,:][ciudad3_indice]

indice_min3 = np.argmin(temperaturas[2,:]) # buscamos el indice minimo para la ciudad 3
ciudad3_min = indice_min3
temp_min_3 = temperaturas[2,:][indice_min3]

for i in range(3):
    semanas = f"semana {i+1}"
    index_max = np.argmax(temperaturas[i])# aqui hemos recorrido el array con un bucle for para
    #conseguir lo mismo que en las lineas de arriba pero evitando tener que escribir ciudad por ciudad
    temp_max = temperaturas[i][index_max]

    index_min = np.argmin(temperaturas[i])
    temp_min = temperaturas[i][index_min]
   
    print(f"\nla {semanas} tiene el dia {index_max} {temp_max} grados ")
print(f"\nlas temperaturas menores de 20 grados son {temp_menos_20}\n")
print(f"las temperaturas mayores de 30 grados son {temp_mas_30}\n")
