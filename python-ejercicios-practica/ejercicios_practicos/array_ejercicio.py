""" 
Tienes un array que almacena las ventas de varios productos en diferentes fechas.
 Cada fila contiene la fecha de la venta, el nombre del producto y el monto de la venta. Debes:

	1.	Crear un array con las ventas de varios productos, que incluya la fecha (como string),
     el nombre del producto (como string), y el monto de la venta (como número).
	2.	Calcular el monto total de ventas por producto.
	3.	Identificar el producto con el monto de venta más alto.
	4.	Mostrar el monto de ventas por mes (filtrar por mes usando las fechas)."""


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

montos = ventas[:,2].astype(int)
productos_unicos = np.unique(ventas[:,1])
lista_suma_x_producto = []
for producto in productos_unicos:
    suma_x_producto = sum(montos[producto == ventas[:,1]])
    lista_suma_x_producto.append(int(suma_x_producto))
    print(f"producto {producto} venta {suma_x_producto}")
print("")

index_max = np.argmax(lista_suma_x_producto)
producto_mayor = productos_unicos[index_max]
venta_mayor = lista_suma_x_producto[index_max]
print(f" producto mayor : {producto_mayor} con una venta de {venta_mayor}")

meses = np.array([mes[5:7]for mes in ventas[:,0]])
meses_unicos = np.unique(meses)
print("venta por producto de cada mes")
lista_venta_meses = []
for mes in meses_unicos:
    venta_x_mes = sum(montos[mes == meses])
    lista_venta_meses.append(venta_x_mes)
    print(f" el  mes {mes} venta {venta_x_mes}")

indice_max = np.argmax(lista_venta_meses)
mes_mayor = meses_unicos[indice_max]
venta_mayo_mes = lista_venta_meses[indice_max]
print(f" el mes con mayor venta es el mes {mes_mayor} con {venta_mayo_mes} de venta")