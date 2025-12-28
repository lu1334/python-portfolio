"""Tienes un array que almacena las ventas de varios productos en diferentes fechas.
 Cada fila contiene la fecha de la venta, el nombre del producto y el monto de la venta. Debes:

1.	Crear un array con las ventas de varios productos, que incluya la fecha (como string),
    el nombre del producto (como string), y el monto de la venta (como número).
2.	Calcular el monto total de ventas por producto.
3.	Identificar el producto con el monto de venta más alto.
4.	Mostrar el monto de ventas por mes (filtrar por mes usando las fechas"""

import numpy as np

ventas = np.array([
    ['2022-01-01', 'Producto A', '100'],
    ['2022-01-02', 'Producto B', '150'],
    ['2022-01-03', 'Producto A', '200'],
    ['2022-02-01', 'Producto B', '300'],
    ['2022-02-02', 'Producto C', '250'],
    ['2022-03-01', 'Producto A', '100'],
    ['2022-03-02', 'Producto C', '200'],
    ['2022-03-03', 'Producto B', '400']
])

fechas = np.array([x[5:7]for x in ventas[:,0]])
fechas_unicas = np.unique(fechas)
productos_unicos = np.unique(ventas[:,1])
montos = ventas[:,2].astype(int)
ventas_totales = []
for producto in productos_unicos:
    ventas_por_producto = sum(montos[producto == ventas[:,1]])
    ventas_totales.append(ventas_por_producto)
    print(f"{producto} venta : {ventas_por_producto}")

    
index_max = np.argmax(ventas_totales)
producto_mayor = productos_unicos[index_max]
mayor_venta = ventas_totales[index_max]
print(f"\nel producto con la mayor venta fue:\n")
print(f"{producto_mayor} : con {mayor_venta}")


for fecha in fechas_unicas:
    venta_por_mes = montos[fecha == fechas]
    venta_final = sum(venta_por_mes)
    print(f"mes {fecha} venta: {venta_final}")