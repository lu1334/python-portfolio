""" Supongamos que trabajas en una empresa que fabrica dispositivos electrónicos y quieres
analizar los datos de calidad de los componentes utilizados en la producción de dichos
dispositivos. Tienes un conjunto de datos que contiene información sobre la fecha de
producción, el tipo de componente, el lote al que pertenece el componente y la
puntuación de calidad del componente (un número entre 0 y 100). Quieres analizar estos
datos para determinar cuál es el tipo de componente con la puntuación de calidad más
alta, cuántos componentes se produjeron en cada mes y cuál es la puntuación de calidad
promedio de cada tipo de componente """
print("")
import numpy as np

# Crear un array con los datos
datos = np.array([['2022-01-01', 'Componente 1', 'Lote A', 80],
                  ['2022-01-15', 'Componente 1', 'Lote B', 90],
                  ['2022-02-01', 'Componente 2', 'Lote C', 85],
                  ['2022-02-15', 'Componente 2', 'Lote D', 95],
                  ['2022-03-01', 'Componente 1', 'Lote E', 75],
                  ['2022-03-15', 'Componente 2', 'Lote F', 90]])

componentes = np.unique(datos[:,1])# extraemos solo los componentes unicos
calidad = datos[:,3]
for i in range(len(componentes)):
    datos_compnt = calidad[componentes[i] == datos[:,1]]#usamos un bucle for para recorrer los 
  # componentes y luego poder a traves de una condicion encotrar su valor asociado (calidad)  
    indice_max = np.argmax(datos_compnt)
    calidad_max = datos_compnt[indice_max]
    print(f"calidad mas alta:{componentes[i]} {calidad_max}")#parte una completada
     

 #comenzamos parte 2   
fechas = datos[:,0]
meses = np.array([fecha[5:7] for fecha in fechas])
meses_unicos = np.unique(meses)
grupo_componentes = datos[:,1]
print("____________")
for mes in meses_unicos:
    cant_componentes = grupo_componentes[mes == meses]#aqui exraemos los componentes
#si mes es igual a meses entonces se extaren los componentes asociados a ese mes
    print(f"{mes} {cant_componentes}")
print("_______________")

#tercera parte del ejercicio
for i in componentes:
    componentes_promdedio =calidad[ i == grupo_componentes]
    promedio = np.mean(componentes_promdedio.astype(float))
    print(f"{i} : {promedio:.2f}")
    
