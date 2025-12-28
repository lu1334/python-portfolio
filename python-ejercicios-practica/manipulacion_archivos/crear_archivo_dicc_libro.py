archivo_ejer_dicc_libro = """ 	2.	Funciones de Gestión:
	•	Crea las siguientes funciones para gestionar el inventario:
	•	agregar_libro(titulo, autor, cantidad, precio):
      Agrega un nuevo libro al inventario con el título, autor,
        cantidad y precio indicados. Si el libro ya existe, actualiza su cantidad y precio.
	•	eliminar_libro(titulo): Elimina un libro del inventario.
      Si el libro no existe, muestra un mensaje indicando que no se encuentra en el inventario.
	•	actualizar_stock(titulo, cantidad): 
    Aumenta la cantidad en stock del libro en el valor especificado.
      Si el libro no existe, muestra un mensaje indicando que no se encuentra en el inventario.
	•	calcular_valor_inventario(): Calcula e imprime el valor total del inventario,
      multiplicando el precio por la cantidad de cada libro y sumando estos valores.
	3.	Pruebas de Funcionalidad:
	•	Prueba las funciones haciendo lo siguiente:
	•	Agrega un libro nuevo al inventario.
	•	Elimina un libro del inventario.
	•	Actualiza el stock de un libro existente.
	•	Calcula el valor total del inventario. """

with open("archivo_ejer_dicc_libro.txt","w") as archivo:
    for datos in archivo_ejer_dicc_libro:
        archivo.write(datos)
import os
if os.path.exists("archivo_ejer_dicc_libro"):
    os.remove("archivo_ejer_dicc_libro")
    print("archivo eliminado")
