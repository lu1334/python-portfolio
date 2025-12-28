""" Ejercicio 3: Análisis de Producción (Array)

Tienes un array que almacena la producción mensual de 4 productos diferentes en 6 meses
Debes calcular el producto con la mayor producción total, 
el mes con mayor producción total y el promedio mensual por producto.
 """
import numpy as np
produccion = np.array([
    [500, 600, 550, 580, 610, 630],  # Producto 1
    [400, 450, 430, 420, 440, 460],  # Producto 2
    [300, 320, 330, 340, 350, 360],  # Producto 3
    [700, 720, 710, 750, 730, 760]   # Producto 4
])
meses = np.array(["enero","febrero","marzo","abril","mayo","junio"])
for mes in range(len(meses)):
    suma_produccion =np.sum(produccion,axis = 1)#sumamos la produccion de cada producto a lo largo de la fila
    index_mayor = np.argmax(suma_produccion)#buscamos el indice mayor
    producto_mayor = suma_produccion[index_mayor]#buscamos el elemento con la mayor cantidad 
    # a traves de su indice
    suma_meses_produccion = np.sum(produccion,axis = 0)#buscamos el mes mayor con su indice
    index_mes_mayor = np.argmax(suma_meses_produccion)
    mes_mayor = meses[index_mes_mayor]

    promedio = np.mean(produccion,axis = 0)
    print(f"promedio mes {meses[mes]}: {promedio[mes]}")
print(f" el producto_{index_mayor +1} con una produccion de {producto_mayor} es el mayor")
print(f"{mes_mayor} : es el mes con mayor produccion")
