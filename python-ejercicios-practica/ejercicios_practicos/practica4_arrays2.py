"""crea un arrays llenos de 1nos con una longitud dada por el usuario"""

import numpy as np

longitud = int(input("ingrese un numero :"))

arrays_unos = np.ones(longitud)

print(arrays_unos)

"""cambia la forma del array para que tenga una extructura de tipo (fila,columnas)"""



filas = int(input("ingrese la cantidad de filas :"))
columnas = int(input("ingrese la cantidad de columnas :"))

if filas * columnas == longitud:
    arrays_reformado = arrays_unos.reshape(filas,columnas)
    print(f"este es el array reformado: {arrays_reformado}")
else:
    print("no se puede crear el array con las medidas dadas")

"""crea una matrix identdad con la misma forma del array anterior"""
espejo = np.eye(filas,columnas)
print(f"array espejo del anterior es {espejo}")



