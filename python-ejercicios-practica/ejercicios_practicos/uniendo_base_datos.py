""" Ejercicio 1: Uniendo Bases de Datos (Lista de tuplas)

Dos tiendas tienen bases de datos diferentes de sus clientes y sus compras.
 Debes combinar la información de ambas bases de datos en una sola lista de tuplas,
   que contenga solo los clientes que aparecen en ambas tiendas, junto con su información de compra.
 """
tienda_1 = [("Carlos", "carlos@example.com", 3), ("Ana", "ana@example.com", 5),
             ("Luis", "luis@example.com", 2)]

tienda_2 = [("Carlos", "Calle A", ["Producto1", "Producto2"])
            , ("Luis", "Calle B",["Producto3"]), ("Pedro", "Calle C",["Producto4"])]

datos1 = {nombre for nombre,_,_ in tienda_1}
datos2 = {nombre for nombre,_,_ in tienda_2}

clientes_unicos = list(set(datos1.intersection(datos2)))# set con los nombres que se repiten en ambas listas
lista_clientes = []

for nombre in clientes_unicos:
    dato_1 = next(d for d in tienda_1 if d[0] == nombre)
    dato_2 = next(d for d in tienda_2 if d[0] == nombre)
    union_datos = (dato_1[0],dato_1[1],dato_1[2],dato_2[1],dato_2[2])
    lista_clientes.append(union_datos)
print(lista_clientes)
