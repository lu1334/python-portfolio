""" Filtrar las ventas de cada categoría por separado.
Calcular el monto total de ventas por categoría.
Determinar qué categoría tuvo el mayor monto de ventas en el mes.
(Opcional) Calcular el promedio diario de ventas por categoría.
 """
import numpy as np
ventas = np.array([
    ['2023-09-01', 500, 'Electrónica'],
    ['2023-09-01', 150, 'Ropa'],
    ['2023-09-01', 120, 'Alimentos'],
    ['2023-09-02', 200, 'Electrónica'],
    ['2023-09-02', 180, 'Ropa'],
    ['2023-09-03', 230, 'Alimentos'],
    ['2023-09-03', 100, 'Ropa'],
    ['2023-09-04', 250, 'Electrónica'],
    ['2023-09-04', 80, 'Alimentos'],
    ['2023-09-05', 300, 'Ropa'],
    ['2023-09-05', 210, 'Alimentos']
])
categorias = ventas[:,2]# extraemos la columna con todas las categorias
categorias_unicas = np.unique(categorias)#unificamos las categorias unicas
monto = ventas[:,1].astype(int)# extraemos la columna con los montos
for categoria in categorias_unicas:
 #recorremos las categorias!!   
    datos_monto = monto[categorias == categoria]#utilizando una condicion "categoria == categorias"
    monto_total = np.sum(datos_monto)#sumamos todos los montos
    index_max = np.argmax(datos_monto)
    venta_mayor = datos_monto[index_max]  
    promedio = np.mean(datos_monto)
    print(f"categoria {categoria}\t total venta: {monto_total} \t venta mayor {venta_mayor}")
    print(f" promedio de venta : {promedio:.2f}")


print("______________")
