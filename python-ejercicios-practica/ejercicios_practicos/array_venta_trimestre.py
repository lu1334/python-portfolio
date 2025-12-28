"""Ejercicio: Análisis de Ventas Trimestrales
Tienes un conjunto de ventas trimestrales de 4 productos durante los últimos 4 trimestres. Debes:

Crear un array de 4x4 que almacene las ventas.
Calcular el total de ventas por trimestre.
Encontrar el trimestre con las ventas más altas
Calcular el promedio de ventas por producto durante el año."""
import numpy as np

ventas_trimestrales = np.array([
    [1200, 1300, 1250, 1100],  # Producto 1
    [900, 950, 1000, 1050],    # Producto 2
    [800, 850, 870, 920],      # Producto 3
    [1000, 1020, 1100, 1080]   # Producto 4u
])
productos = []
ventas_trimestre_producto = np.sum(ventas_trimestrales,axis = 1)
print("\n-----VENTAS POR PRODUCTO---------")
for venta in range(4):
    productos.append(f"producto_{venta +1}")
    print(f"{productos[venta]} : {ventas_trimestre_producto[venta]} de venta")
print("\n-------VENTAS POR TRIMESTRE------------")
#calcular trimestre
venta_trimestre = np.sum(ventas_trimestrales,axis = 0)
for indice,valor in enumerate(venta_trimestre,start = 1):
    print(f"trimeste {indice} - {valor}")

#calcular promedio
for i in range(len(ventas_trimestre_producto)):
    promedio = np.mean(ventas_trimestrales,axis = 1 )
    print(f"{productos[i]} : {promedio[i]:.2f} de promedio")
