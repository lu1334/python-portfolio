""" jercicio 1: Control de Stock en un Almacén
Descripción: En un almacén tienes diferentes productos 
con su cantidad en stock y el precio por unidad. Debes:
Crear un array para almacenar los datos de stock y precios.
Calcular el valor total de cada producto en el almacén (cantidad * precio).
Mostrar el valor total del stock del almacén. """

"""Datos:
Productos: ["producto_A", "producto_B", "producto_C", "producto_D"]
Cantidades en stock: [50, 30, 20, 100]
Precios por unidad: [5.5, 7.0, 3.75, 2.0]"""
import numpy as np
productos =  ["producto_A", "producto_B", "producto_C", "producto_D"]
Cantidades_en_stock = [50, 30, 20, 100]
precios_por_unidad =  [5.5, 7.0, 3.75, 2.0]

productos = np.array(productos)
Cantidades_en_stock = np.array(Cantidades_en_stock)
precios_por_unidad = np.array(precios_por_unidad)
valor_cada_producto = Cantidades_en_stock * precios_por_unidad
valor_total = sum(valor_cada_producto)

for i in range(len(productos)):
    print(f" producto: {productos[i]} valor total {valor_cada_producto[i]}")

print(f"valor_total {valor_total}")