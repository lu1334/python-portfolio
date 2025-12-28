""" Una red social tiene una base de datos de usuarios y sus correspondientes amistades.
Crea un programa que tome una base de datos de una red social como una lista de
tuplas, donde cada tupla contiene el nombre del usuario y una lista de sus amigos. Los
nombres repetidos en la lista de amigos corresponden a usuarios con varias cuentas
diferentes. Deberas eliminar las cuentas duplicadas y después devolver una tupla de
tuplas que contiene el número real de amigos por usuario y el usuario con más amigos.
Pista 1: Tus datos de entrada podrían ser así —>""" 
red_social = [('Juan', ["Maria", "Pedro","Luis",'yo']),
               ("Maria", ['Juan', 'Pedro','Juan']),
                 ("Pedro", ["Juan", "Maria"]), ("Luis", ['Juan'])]
listas_de_cuentas = []
for amigos,cuentas in red_social:
    sin_duplicados = list(set(cuentas))#coonvertimos la lista a set para extraer los duplicados
    listas_de_cuentas.append((amigos,len(sin_duplicados)))#luego añadimos las cuentas sin duplicados
    usuario_con_mayor = max(listas_de_cuentas,key = lambda x:x[1])
tuple_cuentas = tuple(listas_de_cuentas)
print(tuple_cuentas)
print("el usuario con mayor numero de cuentas es :",usuario_con_mayor)
    
    
    
    
    