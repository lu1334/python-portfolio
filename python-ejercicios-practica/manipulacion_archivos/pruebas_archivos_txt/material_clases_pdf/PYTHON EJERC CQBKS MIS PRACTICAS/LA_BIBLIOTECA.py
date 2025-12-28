""" Una biblioteca tiene una lista de libros y sus autores. Crea un programa que tome la lista
de libros y sus autores como una lista de tuplas, donde cada tupla contiene el título del
libro y el nombre del autor, y devuelva una nueva lista de tuplas que contenga el título del
libro y el apellido del autor. """

lista_libros = [('El aleph', 'Jorge Luis Borges'),
                 ('Cien años de soledad', 'Garbriel Garcia Márquez'),
                   ('La ciudad y los perros','Mario Vargas Llosa')]
nueva_lista_libros = []

for titulo,nombre_apellidos in lista_libros:
    split_nombre = nombre_apellidos.split()#dividimos los nombre con split, para luego poder extraerlos
    apellidos = split_nombre[-1]
    nueva_lista_libros.append((titulo,apellidos))#creamos lista con los nombres
    
print(nueva_lista_libros)
    