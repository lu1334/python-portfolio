array_temperatura = """ Ejercicio: Análisis de Temperaturas Diarias

Imagina que tienes un sensor que registra las temperaturas diarias de una ciudad durante una semana. Necesitas analizar estos datos para extraer cierta información.

Instrucciones

	1.	Crear el array de temperaturas:
	•	Crea un array de temperaturas con los datos de una semana, en grados Celsius.
      Por ejemplo: [18.5, 21.2, 19.8, 23.4, 20.1, 22.0, 17.6].
	2.	Realizar las siguientes operaciones:
	•	Calcular la temperatura media: Suma todas las temperaturas y divide por el número de días.
	•	Encontrar la temperatura máxima y mínima: Determina los valores máximo y mínimo en el array.
	•	Identificar los días cálidos y fríos:
	•	Un día se considera cálido si la temperatura es mayor a la media.
	•	Un día se considera frío si la temperatura es menor o igual a la media.
	•	Crea un nuevo array con las temperaturas de los días cálidos.
	•	Crea otro array con las temperaturas de los días fríos.
	•	Contar cuántos días fueron cálidos y cuántos fríos.
	3.	Mostrar los resultados:
	•	Imprime la temperatura media.
	•	Imprime la temperatura máxima y mínima.
	•	Muestra el array de días cálidos y el array de días fríos, 
    junto con la cantidad de días en cada categoría. """

with open("array_temperatura.txt","w") as archivo:
    for array in array_temperatura:
        archivo.write(array)
array_temp_archivo = ""
try:
    with open("array_temperatura.txt","r") as archivo:
        array_temp_archivo = archivo.read()
       
except FileNotFoundError:
    print(f"archivo {array_temp_archivo} no encontrado")
else:
    print(f"archivo ejercicio array {array_temp_archivo}")

import numpy as np
array_temperatura = [18.5, 21.2, 19.8, 23.4, 20.1, 22.0, 17.6]

def decorador_array(funcion):
    def envoltura(*args,**kwargs):
        print(f"\n el resultado de {funcion.__name__} es :\n")
        promedio = funcion(*args,**kwargs)
        print("a lo largo de la semana\n")
        return promedio
    return envoltura
@decorador_array
def valor_maximo_minimo(array_temperatura):
    array_semana = np.array(["lunes","martes","miercoles","jueves","viernes","sabado","domingo"])
    index = np.argmax(array_temperatura)
    temp_mayor = array_temperatura[index]
    dia_mayor = array_semana[index]
    print(f"el dia con mayor temperatura es  el {dia_mayor} con {temp_mayor} grados de temperatura")
    index_menor = np.argmin(array_temperatura)
    temp_menor = array_temperatura[index_menor]
    dia_menor = array_semana[index_menor]
    print(f"el dia con menor temperatura es el {dia_menor} con {temp_menor} grados de temperatura")
@decorador_array
def dias_temperatura(array_temperatura):
    list_calidos = []
    list_frios = []
    promedio_medio = np.mean(array_temperatura)
    for dias_temperatura in array_temperatura:
        if dias_temperatura > promedio_medio:
            list_calidos.append(dias_temperatura)
        else:
            list_frios.append(dias_temperatura)
    array_calido = np.array(list_calidos)        
    array_frio = np.array(list_frios)
    print(f"array calido:\n{array_calido}")
    print(f"array frio:\n{array_frio}")
    print(f" los dias calidos fueron {len(array_calido)} dias\nlos dias frios fueron {len(array_frio)} dias")         

@decorador_array
def promedio_temperatura(array_temperatura): 
    promedio = np.mean(array_temperatura)
    print(f"promedio {promedio:.2f} de temperatura")

promedio = promedio_temperatura(array_temperatura)

valor_maximo_minimo(array_temperatura)

dias_temperatura(array_temperatura)