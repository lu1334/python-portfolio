"""DE DATOS - VENTAS POR MES
Supongamos que tienes un conjunto de datos de ventas de una tienda durante un año.
Cada fila representa una venta y tiene tres columnas: la fecha de la venta,
 el monto de la venta y la categoría de producto vendido (por ejemplo, electrónicos, ropa, alimentos, etc.)
 . Quieres analizar estos datos para determinar cuánto fue el monto total de ventas en cada mes.
   Para ello, puedes usar NumPy para cargar los datos en un array de 3 columnas y n filas,
     donde n es el número de ventas. Luego, puedes usar operaciones de NumPy 
     para filtrar los datos por mes y sumar los montos de venta correspondientes
(Pista 1) Tu array de entrada puede tener un a forma de este"""
import numpy as np

# Datos de ventas de la tienda
ventas = np.array([
['2022-01-01', 100, ' ropa'],
['2022-01-02', 200,'alimentos'],
['2022-01-03',150, ' ropa'],
['2022-02-01',120, 'alimentos'],
['2022-02-02',180,"electronicos"],
['2022-02-03',200,"alimentos"],
['2022-03-01',90, 'ropa'],
['2022-03-02', 110, 'electrónicos'],
['2022-03-03', 100, 'alimentos']])

fechas = ventas[:,0]#extraemos las fechas de todas las filas
fechas_mes = np.array([fecha[:7] for fecha in fechas])#extraemos solo el año con el mes
monto = ventas[:,1].astype(float)# extraemos el monto de dinero de cada mes toda la fila 2(1)
meses_unicos = np.unique(fechas_mes)#cogemos todos los meses que se repiten para calcular sus datos

for mes in meses_unicos:
  datos = monto[fechas_mes == mes]#aqui estamos cogiendo todos los datos que contienen esos meses antes
  #extraidos por ejemplo el mes 1 tiene(100,200,150)
  suma_total = np.sum(datos) #sumamos todos los datos 
  print(f"{mes} : {suma_total}")
