import numpy as np

# Datos de clima: [temperatura, humedad, presión, mes]
clima = np.array([
    [20, 70, 1009, 1], [18, 75, 1012, 2], [16, 72, 1011, 2], 
    [19, 73, 1011, 2], [22, 65, 1008, 3], [25, 60, 1010, 4], 
    [22, 60, 1013, 4], [24, 59, 1010, 4], [25, 61, 1011, 4], 
    [28, 50, 1007, 5], [30, 45, 1005, 6], [10, 45, 1005, 6], 
    [32, 40, 1002, 7], [30, 35, 1003, 8], [33, 35, 1001, 8], 
    [32, 35, 1004, 8], [31, 45, 1003, 9], [28, 50, 1006, 10], 
    [27, 48, 1008, 10], [25, 60, 1010, 11], [22, 70, 1011, 12]
])

# Extraemos los meses únicos
meses = np.unique(clima[:, 3])

# Temperatura promedio por mes
print("Temperatura promedio por mes:")
for mes in meses:
    # Filtrar los datos por mes
    datos_meses = clima[clima[:, 3] == mes]
    
    # Calcular el promedio de temperatura (columna 0)
    promedio_temperatura = np.mean(datos_meses[:, 0])
    print(f"Mes {int(mes)}: {promedio_temperatura:.2f}°C")

# Cálculo del promedio anual para temperatura, humedad y presión
promedio_temp_anual = np.mean(clima[:, 0])  # Columna de temperatura
promedio_humedad_anual = np.mean(clima[:, 1])  # Columna de humedad
promedio_presion_anual = np.mean(clima[:, 2])  # Columna de presión

print(f"\nPromedio anual de temperatura: {promedio_temp_anual:.2f}°C")
print(f"Promedio anual de humedad: {promedio_humedad_anual:.2f}%")
print(f"Promedio anual de presión atmosférica: {promedio_presion_anual:.2f} hPa")
