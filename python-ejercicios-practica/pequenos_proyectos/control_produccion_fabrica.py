""" Proyecto: Control de Producción Mensual en una Fábrica
Descripción:

Una fábrica produce diferentes tipos de productos cada mes y lleva un registro de:

Número de productos fabricados.
Horas trabajadas.
Costos totales. 
Calcular el promedio de productos fabricados,
 horas trabajadas y costos totales para cada mes.
Identificar el mes con la mayor cantidad de productos fabricados. """

import numpy as np
produccion = np.array([
    # [productos_fabricados, horas_trabajadas, costo_total, mes]
    [500, 160, 10000, 1],
    [600, 175, 11000, 1],
    [550, 165, 10500, 2],
    [530, 160, 10300, 2],
    [300, 120, 20340, 3],
    [590, 160, 10300, 3],
    [320, 110, 20110, 4],
    [490, 138, 10322, 5],
    [303, 170, 21340, 6],
    # Agrega más datos para otros meses
])

meses = np.unique(produccion[:,3])

for mes in meses:
    datos = produccion[produccion[:,3]== mes]
    prod_fabricados = np.mean(datos[:,0])
    horas_trabajadas = np.mean(datos[:,1])
    costo_total = np.mean(datos[:,2])
    mes_mayor_prod_fabric = np.max(mes)

    print(f""" Promedio productos fabricados:\n {mes}: {prod_fabricados:.2f}\n
    Promedio horas trabajadas :\n {mes}: {horas_trabajadas:.2f}\n
    Promedio de coste total :\n {mes}: {costo_total:.2f}""")
print(f"El mes con la mayor produccion es {mes_mayor_prod_fabric}")