import numpy as np

ventas = {
    'Electrodomésticos': {
        'Lavadora': np.array([300, 400, 350]),
        'Refrigerador': np.array([500, 450, 600]),
        'Microondas': np.array([200, 250, 300])
    }
}

# Convertir los valores en una lista de arrays
ventas_electrodomesticos = list(ventas['Electrodomésticos'].values())
print(ventas_electrodomesticos)
# Convertir la lista de arrays en un array bidimensional
ventas_electrodomesticos_array = np.array(ventas_electrodomesticos)

# Sumar las ventas a lo largo de las columnas (sumar por trimestre)
ventas_totales_por_trimestre = np.sum(ventas_electrodomesticos_array, axis=0)

print("Ventas totales por trimestre en Electrodomésticos:", ventas_totales_por_trimestre)