import numpy as np

array_aletorio = np.random.randint(1,101, size = 15)# creamos un numero aleatorio
print(array_aletorio)

arrays_decimales = np.random.random(15)#creamos numero aleatorio de numeros decimales
print(arrays_decimales)




array_resta = array_aletorio - arrays_decimales#restamos arrays
print(f"la resta es {array_resta}")

array_resta = np.subtract(array_aletorio ,arrays_decimales)# restamos usando la funcion subtract
print(array_resta)

multi_array = np.multiply(array_aletorio,arrays_decimales)#multiplicacion de array
print(f"multiplicacion de los arrays {multi_array}")

"""encuentra el valor mas alto del primer array"""
mas_alto = np.max(array_aletorio)
print(f"el valor mas alto es el {mas_alto}")

"""calcula la media de los arrays"""
media_aleatorio = np.mean(array_aletorio)
print(f" la media es {media_aleatorio:.2f}")

media_decimales = np.mean(arrays_decimales)
print(f" la media es {media_decimales:.2f}")

"""calcular la mediana"""
la_mediana = np.median(array_aletorio,arrays_decimales)

print(la_mediana)