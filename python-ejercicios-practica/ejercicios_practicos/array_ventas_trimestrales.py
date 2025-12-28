""" Ejercicio 2: Análisis de Ventas Trimestrales
Descripción: Una tienda registra las ventas trimestrales
 de 5 productos en tres trimestres diferentes. Debes:

Almacenar las ventas en un array de 5x3.
Calcular el total de ventas por producto.
Calcular el trimestre con mayores ventas totales.
Calcular el promedio de ventas por producto en los trimestres.
 """
import numpy as np

ventas_trimestrales = np.array([
    [1500, 1800, 1600],  # Producto 1
    [1750, 1600, 1700],  # Producto 2
    [1600, 1700, 1800],  # Producto 3
    [1550, 1650, 1750],  # Producto 4
    [1700, 1750, 1800]   # Producto 5
])
print("\nlas ventas por productos han sido:\t")
ventas_x_productos = np.sum(ventas_trimestrales,axis = 1)
ventas_trimestres = np.sum(ventas_trimestrales,axis = 0)
indice_vt = np.argmax(ventas_trimestres)
venta_mayor = ventas_trimestres[indice_vt]
promedio = np.mean(ventas_trimestrales,axis = 0)

for i in range(5):
    productos = f"producto_{i +1}"
    print(f"{productos} : {ventas_x_productos[i]}")
print(f"el promedio de ventas ha sido: {promedio}")
print(f"el trimestre con mayores ventas ha sido : trimestre {indice_vt+1} con {venta_mayor} ventas\n")