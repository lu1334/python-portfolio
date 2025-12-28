""" Ejercicio 2: Diccionario con Arrays

Tienes un diccionario que almacena las ventas trimestrales
 de productos en tres categorías. Debes calcular las ventas totales por producto,
   el trimestre con más ventas en cada categoría, y la venta promedio por trimestre.
 """
import numpy as np
ventas = {
    'Electrodomésticos': {
        'Lavadora': np.array([300, 400, 350]),
        'Refrigerador': np.array([500, 450, 600]),
        'Microondas': np.array([200, 250, 300])
    },
    'Muebles': {
        'Sofá': np.array([150, 200, 180]),
        'Mesa': np.array([120, 140, 160]),
        'Silla': np.array([80, 100, 90])
    },
    'Electrónica': {
        'Televisor': np.array([1000, 1100, 1200]),
        'Laptop': np.array([900, 950, 1000]),
        'Celular': np.array([600, 650, 700])
    }
}
lista_ventas = []
for categoria,productos in ventas.items():
    for producto,montos in productos.items():
        todas_las_ventas = np.array(montos)
        ventas_x_producto = np.sum(todas_las_ventas)
        index_trimestre = np.argmax(montos)+1
        promedio = np.mean(montos)
        print("venta por producto",producto ,":",ventas_x_producto)
        print("trimestre con mas venta:",index_trimestre)
        print("promedio por producto:",promedio)
