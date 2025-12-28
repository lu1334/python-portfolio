""" Una compañía tiene dos bases de datos de clientes. La primera base de datos contiene
el nombre del cliente, la dirección de correo electrónico y el número de teléfono. La
segunda base de datos contiene el nombre del cliente, la dirección y el historial de
pedidos. Escribe un programa que tome las dos bases de datos como listas de tuplas y
devuelva una nueva lista de tuplas que contenga solo los clientes que aparecen en
ambas bases de datos. Los clientes se consideran iguales si tienen el mismo nombre """

base_datos1 = [("Juan", "juan@example.com", "555-1234"), ("Maria",
"maria@example.com", "555-5678"),("Pedro", "pedro@example.com", "555-9012")]
                                   
base_datos2 = [("Juan", "Calle 123", ["Libro1", "Libro2"]), ("Maria", "Calle 456", ["Libro3"]),
("Luis", "Calle 789", ["Libro4"])]
nombres_1 = []
nombres_2 = []
lista_tuplas = []
for nombre,email,telefono in base_datos1:
    nombres_1.append(nombre)
for nombre2,email2,telefono2 in base_datos2:
    nombres_2.append(nombre2)

set1_nombre = set(nombres_1)
set2_nombre = set(nombres_2)
set_nombres_3 = set()
set_nombres_3 = tuple(set1_nombre.intersection(set2_nombre))
print(f" lista de TUPLAS {set_nombres_3}")
nombre = "Juan"
lista_tuplas.append((set_nombres_3))
datos_1 = next(d for d in base_datos1 if d[0]== nombre)
datos_2 = next(d for d in base_datos2 if d[0]== nombre)
datos = "___".join(datos_2[2])
print(f"nombre {datos_1[0]} email {datos}")