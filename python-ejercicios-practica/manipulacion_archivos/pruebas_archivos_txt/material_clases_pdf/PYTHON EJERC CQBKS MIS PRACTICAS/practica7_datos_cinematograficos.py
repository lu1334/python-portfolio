"""DATOS CINEMATOGRÁFICOS
Supongamos que tienes un conjunto de datos de películas que contiene información
sobre su título, género, duración, año de lanzamiento y calificación. Quieres analizar
estos datos para determinar cuál es el género de película más popular, cuántas películas
se lanzaron en cada década y cuál es la duración promedio de cada género de película."""

import numpy as np

# array con datos de peliculas
peliculas = np.array([ 
#titulo ,    genero,  popular, año, calificacion
    ['Peli 1', 'Comedia', 120, 1990, 8.5],
    ['Peli 2', 'Acción', 110, 2005, 7.8],
    ['Peli 3', 'Drama', 95, 2010, 6.9],
    ['Peli 4', 'Comedia', 100, 1985, 7.5],
    ['Peli 5', 'Acción', 130, 2015, 8.1],
    ['Peli 6', 'Drama', 115, 2000, 6.7],
    ['Peli 7', 'Comedia', 90, 1995, 8.2],
    ['Peli 8', 'Acción', 105, 2010, 7.4],
    ['Peli 9', 'Drama', 125, 1980, 6.8],
    ['Peli 10', 'Comedia', 95, 2000, 8.0]
])


genero,conteo = np.unique(peliculas[:,1],return_counts = True)# obtenemos los generos,conteos
conteo_desc = np.argsort(conteo)[::-1]#obtenmos los indices de mayor a menor del array conteo
                                     #en este caso el resultado es [1,2,0]

#extraemos el genero mas popular
genero_popular = genero[conteo_desc[0]]#"[conteo_desc[0]]" contiene el indice de conteo de valor mayor

print(f"El genero mas popular es {genero_popular.upper()}")
# primera parte del ejercicio completada

#aqui empezamos la segunda parte del ejercicio
decadas = np.unique(peliculas[:,3].astype(int)//10 * 10)#creamos array con las decadas a tratar
conteos_decadas = []#creamos listas para almacenar los conteos de las decadas
                    #realmente no necesitamos la lista
for decada in decadas:
    conteo = np.count_nonzero((peliculas[:,3].astype(int) >= decada)&(peliculas[:,3].astype(int)< decada +10))
    conteos_decadas.append(conteo)# esta lista en realidad no era necesaria
    print(f"en la decada de los {decada} se crearon {conteo} peliculas")

#tercera parte del ejercicio

todos_generos = peliculas[:,1]
duraciones = peliculas[:,2]
duracion_media = np.zeros(len(genero))

for i in range(len(genero)):
    duracion_media[i] = np.mean(duraciones[todos_generos == genero[i]].astype(float))
    print(f"la duracion media de las peliculas de tipo : {genero[i]} es de {duracion_media[i]:.2f} minutos")
    

