""" Proyecto 1: Suma y Promedio de Precios en Inventario
Descripción: Tienes un inventario de productos con sus precios.
Debes crear un array que contenga los precios y
luego calcular la suma total y el promedio de los precios.
Datos: Usa los siguientes precios de productos para el array: [1.50, 3.75, 2.00, 4.25, 5.50, 2.75].
 """
import numpy as np

array = {1.50, 3.75, 2.00, 4.25, 5.50, 2.75}
print(f" este es el array original : {array}\n")

suma_total = sum(array)
promedio = suma_total / len(array)
print(f" {promedio:.2f}")


array1 = np.array([1.50, 3.75, 2.00, 4.25, 5.50, 2.75])

suma = sum(array1)
promedio1 = np.mean(array1)
print(suma)
print(promedio1)