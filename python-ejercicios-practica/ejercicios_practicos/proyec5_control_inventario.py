""" Proyecto 5: Control de Inventario con Cantidades
Descripción: Tienes dos arrays: uno con los nombres de productos y
 otro con las cantidades disponibles de cada producto. 
Debes verificar cuál es el producto con la mayor cantidad 
en el inventario y cuál tiene la menor cantidad.
Datos:
Productos: ["manzanas", "bananas", "peras", "naranjas", "uvas"]
Cantidades: [50, 20, 30, 45, 25]
 """

import numpy as np

productos = np.array(["manzanas", "bananas", "peras", "naranjas", "uvas"])
cantidades = np.array([50, 20, 30, 45, 25])
list_producto = list(zip(productos,cantidades))

maximo = max(list_producto, key = lambda x: x[1])
print(f" el producto mayor es {maximo[0]},{maximo[1]}")

minimo = min(list_producto, key = lambda x: x[1])
print(f" el producto menor es {minimo[0]}{minimo[1]}")

indice_max = np.argmax(cantidades)
producto_max = productos[indice_max]

index_min = np.argmin(cantidades)
producto_min = productos[index_min]

print(f"el producto con el valor maximo es {producto_max},{cantidades[indice_max]}")

print(f"el producto con el valor minimo es {producto_min},{cantidades[index_min]}")






