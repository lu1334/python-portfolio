""" Proyecto Propuesto: Control de Ventas de una Tienda
Descripción:
Tienes un registro de ventas diarias en una tienda durante varios meses. Para cada día, se registran:

Número de productos vendidos.
Ingresos totales.
Número de clientes.

Debes calcular los valores promedio de ventas, ingresos y clientes para cada mes, y mostrar los resultados.
"""
import numpy as np

ventas = np.array([
 # [ventas, ingresos, clientes, mes]
    [100, 500, 20, 1],
    [150, 750, 30, 1],
    [130, 650, 25, 2],
    [120, 600, 22, 2],
    # Agrega más datos para completar varios meses
])

ventas_mes_1 = ventas[ventas[:,3] == 1]
ventas_mes_2 = ventas[ventas[:,3] == 2]

promedio_ventas_enero = np.mean(ventas_mes_1[:,0])
promedio_ingresos_enero = np.mean(ventas_mes_1[:,1])
promedio_clientes_enero = np.mean(ventas_mes_1[:,2])

promedio_ventas_febrero = np.mean(ventas_mes_2[:,0])
promedio_ingresos_febrero = np.mean(ventas_mes_2[:,1])
promedio_clientes_febrero = np.mean(ventas_mes_2[:,2])

print("El promedio de ventas, ingresos y clientes es el siguiente : ")
print(f"""PROMEDIO MES DE ENERO VENTAS:\n {promedio_ventas_enero}
      \n PROMEDIO DE INGRESOS ENERO: \n {promedio_ingresos_enero}\n
PROMEDIO CLIENTES ENERO : \n {promedio_clientes_enero}\n""")

print(f"""PROMEDIO MES DE FEBRERO VENTAS:\n {promedio_ventas_febrero}
      \n PROMEDIO DE INGRESOS FEBRERO: \n {promedio_ingresos_febrero}\n
PROMEDIO CLIENTES FEBRERO : \n {promedio_clientes_febrero}""")
