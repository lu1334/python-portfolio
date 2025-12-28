"""Ejercicio: Gestión de Ventas en una Tienda
Objetivo:

Calcular el promedio de ventas por mes.
Calcular el total de ventas.
Encontrar el mes con mayores y menores ventas.
Visualizar las ventas de cada mes.
Supongamos que tienes un array de ventas mensuales:"""

import numpy as np

# Datos de ventas [ventas, ingresos, clientes, mes]
ventas = np.array([
    # Datos de enero (mes 1)
    [100, 500, 20, 1],   # Día 1 de enero
    [150, 750, 30, 1],   # Día 2 de enero
    [120, 600, 25, 1],   # Día 3 de enero
    [130, 650, 22, 1],   # Día 4 de enero
    
    # Datos de febrero (mes 2)
    [130, 700, 25, 2],   # Día 1 de febrero
    [140, 720, 28, 2],   # Día 2 de febrero
    [135, 690, 24, 2],   # Día 3 de febrero
    [145, 750, 29, 2],   # Día 4 de febrero
    
    # Datos de marzo (mes 3)
    [160, 800, 32, 3],   # Día 1 de marzo
    [170, 850, 35, 3],   # Día 2 de marzo
    [165, 830, 33, 3],   # Día 3 de marzo
    [175, 880, 36, 3],   # Día 4 de marzo
])

meses = np.unique(ventas[:,3])

for mes in meses: 
    datos = ventas[ventas[:,3] == mes]
    promedio_ventas_mes = np.mean(datos[:,0])
    promedio_ingresos_mes = np.mean(datos[:,1])
    promedio_clientes_mes = np.mean(datos[:,2])
   
    
    print(f"""\n Promedio de ventas {mes}-
          {promedio_ventas_mes}\n Promedio ingresos: {mes}- {promedio_ingresos_mes}\n
        Promedio clientes : \n {promedio_clientes_mes}""")
    
suma_total_ventas = np.sum(ventas[:,0])
suma_total_ingresos = np.sum(ventas[:,1])
suma_total_clientes = np.sum(ventas[:,2])
promedio_venta_anual = np.mean(ventas[:,0])
promedio_ingreso_anual = np.mean(ventas[:,1])
promedio_clientes_anual = np.mean(ventas[:,2])

print(f" la venta total del año ha sido: {suma_total_ventas}\n")
print(f" los ingresos totales del año han sido: {suma_total_ingresos}")
print(f" los clientes totales del año han sido: {suma_total_clientes}\n")
print("")
print(f"El promedio de ventas del año ha sido: {promedio_venta_anual:.2f}")
print(f"El promedio de ingresos del año ha sido: {promedio_ingreso_anual:.2f}")
print(f"El promedio de clientes del año ha sido: {promedio_clientes_anual:.2f}\n")