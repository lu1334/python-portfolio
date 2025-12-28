""" Proyecto 3: Ventas Diarias en una Tienda
Descripción: La tienda registra el número de ventas
diarias durante un mes (30 días). Usa un array para almacenar
las ventas diarias y luego muestra el total de ventas en el mes
y el promedio de ventas por día.
Datos: Puedes generar un array con valores aleatorios 
entre 10 y 50 para simular las ventas diarias.
 """
import numpy as np

ventas_diarias = np.random.randint(10,50,size = 30)
print(f" ventas diarias del mes {ventas_diarias}")
ventas_mes = np.sum(ventas_diarias)

print(f" las ventas mensuales han sido de {ventas_mes}")

promedio = np.mean(ventas_diarias)
print(f"el promedio de las ventas por dia han sido de {promedio:.2f} euros")