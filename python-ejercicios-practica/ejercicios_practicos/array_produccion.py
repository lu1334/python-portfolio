""" Ejercicio 4: Análisis de Producción de una Fábrica
Descripción: Una fábrica produce 4 tipos de productos en cada trimestre durante dos años. Debes:

Almacenar los datos en un array de 4x8 (4 productos x 8 trimestres).
Calcular la producción total de cada producto.
Calcular el trimestre con mayor producción.
Calcular el promedio de producción por trimestre."""

import numpy as np

produccion = np.array([
    [1000, 1200, 1100, 1150, 1050, 1250, 1300, 1350],  # Producto 1
    [950, 1100, 1200, 1250, 1150, 1300, 1350, 1400],   # Producto 2
    [900, 1000, 1050, 1100, 950, 1200, 1250, 1300],    # Producto 3
    [1050, 1150, 1250, 1300, 1100, 1350, 1400, 1450]   # Producto 4
]) 
print("\nla produccion total de cada producto es :\n")
for i in range(4):
    producto = f"producto_{i+1}"
    prod_total = np.sum(produccion[i])
   
    print(f"{producto}: {prod_total}\n")
   
produc_simestre = np.sum(produccion,axis = 0)
index = np.argmax(produc_simestre)
mayor_prodcc = produc_simestre[index]
print(f" trimestre con mayor produccion: {index +1}: {mayor_prodcc}\n")

for i in range(8):
    trimestre = f"trimestre_{i+1}"
    promedio_por_trimestre = np.mean(produccion,axis = 0)
    print(f"{trimestre} : {promedio_por_trimestre}")
    print("")