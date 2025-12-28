lista_libros = [('El aleph', 'Jorge Luis Borges'),
                ('Cien años de soledad', 'Gabriel Garcia Márquez'),
                ('La ciudad y los perros', 'Mario Vargas Llosa')]

nueva_lista = []  # Lista final que contendrá las tuplas con el título y el apellido

for titulo, nombre_completo in lista_libros:
    # Dividimos el nombre completo en palabras
    nombre_dividido = nombre_completo.split()
    # El apellido es el último elemento de la lista después de dividir el nombre
    apellido = " ".join(nombre_dividido[1:])
    # Creamos una nueva tupla con el título del libro y el apellido del autor
    nueva_lista.append((titulo, apellido))

# Mostramos la lista final
print(nueva_lista)