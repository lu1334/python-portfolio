
"""Haz operaciones como calcular la producción total de cada producto,
el mes con mayor producción total y el promedio de producción por mes."""


import numpy as np

produccion = np.array([
    [100, 120, 130, 110, 150, 160],  # Producto 1
    [90, 85, 100, 95, 110, 105],     # Producto 2
    [200, 210, 230, 220, 240, 250],  # Producto 3
    [150, 160, 170, 165, 175, 180]   # Producto 4
])

meses = np.array(['enero','febrero','marzo','abrial','mayo','junio'])
venta_x_producto = np.sum(produccion,axis = 1)
venta_x_meses = np.sum(produccion,axis = 0)
promedio_x_mes = np.mean(produccion,axis = 0)


#mes con mayor produccion total
for mes in range(len(meses)):
    index_mayor = np.argmax(venta_x_meses)
    mes_mayor = meses[index_mayor]
    venta_mayor = venta_x_meses[index_mayor]
    print(f"{meses[mes]} : {venta_x_meses[mes]}")# venta por mes
    print(f"promedio: {meses[mes]} : {promedio_x_mes[mes]}")
    print("")
print(f"mes con mayor venta {mes_mayor}: {venta_mayor}\n")# mes con mayor venta

for producto,venta in enumerate(venta_x_producto,start = 1):
    print(f" producto {producto} ventas {venta}")
