# Base de datos de tienda 1 y tienda 2
tienda_1 = [("Carlos", "carlos@example.com", 3), 
            ("Ana", "ana@example.com", 5), 
            ("Luis", "luis@example.com", 2)]

tienda_2 = [("Carlos", "Calle A", ["Producto1", "Producto2"]), 
            ("Luis", "Calle B", ["Producto3"]), 
            ("Pedro", "Calle C", ["Producto4"])]

# Crear conjuntos con los nombres de los clientes en ambas tiendas
nombres_tienda_1 = {nombre for nombre, _, _ in tienda_1}
nombres_tienda_2 = {nombre for nombre, _, _ in tienda_2}

# Encontrar los nombres comunes en ambas tiendas
nombres_comunes = nombres_tienda_1.intersection(nombres_tienda_2)

# Crear la lista final con la información combinada de los clientes en ambas tiendas
lista_final = []

for nombre in nombres_comunes:
    # Buscar los datos en tienda 1
    datos_tienda_1 = next(d for d in tienda_1 if d[0] == nombre)
    # Buscar los datos en tienda 2
    datos_tienda_2 = next(d for d in tienda_2 if d[0] == nombre)
   
    # Combinar los datos en una tupla
    cliente_completo = (datos_tienda_1[0], datos_tienda_1[1], datos_tienda_1[2], datos_tienda_2[1], datos_tienda_2[2])
    
    # Añadir a la lista final
    lista_final.append(cliente_completo)

# Mostrar el resultado
print(lista_final)