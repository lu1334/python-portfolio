""" Ejercicio 1: Diccionario (Gestión de inventario en una librería)

Tienes una librería que vende libros en diferentes categorías. 
Cada categoría tiene varios libros, y cada libro tiene un precio y una cantidad en stock.
 Debes realizar las siguientes operaciones:

	1.	Crear un diccionario que almacene las categorías como claves y dentro de cada categoría,
      un diccionario con los libros, el precio y la cantidad en stock.
	2.	Agregar un nuevo libro a una categoría existente.
	3.	Actualizar el stock o el precio de un libro existente.
	4.	Eliminar un libro de una categoría.
	5.	Mostrar el inventario completo con cada categoría, sus libros, el precio y el stock.
 """
libreria = {
    'Ficcion': {
        'El Quijote': {'precio': 15, 'stock': 8},
        '1984': {'precio': 12, 'stock': 10}
    },
    'Ciencia': {
        'Breve Historia del Tiempo': {'precio': 20, 'stock': 5},
        'El Gen Egoísta': {'precio': 18, 'stock': 7}
    },
    'Autoayuda': {
        'Los 7 Hábitos de la Gente Altamente Efectiva': {'precio': 22, 'stock': 4},
        'Cómo Ganar Amigos e Influir Sobre las Personas': {'precio': 25, 'stock': 6}
    }
}

def agregar_libro(libreria,categoria,libro,detalles):
    if categoria in libreria:
        libreria[categoria][libro] = {'precio':detalles['precio'],'stock':detalles['stock']}
        print(f"libro {libro} agregado a libreria")
        print(libreria)

def actualizar_stock(libreria,categoria,libro,nuevo_precio,nueva_cantidad):
    if categoria in libreria and libro in libreria[categoria]:
        libreria[categoria][libro]['precio'] = nuevo_precio
        libreria[categoria][libro]['stock'] = nueva_cantidad
        print(f"nuevo precio y cantidad actualizados")
        print(libreria)
def eliminar_libro(libreria,categoria,libro):
    if categoria in libreria and libro in libreria[categoria]:
        del libreria[categoria][libro]
        print(f"libro {libro} eliminado de la categoria {categoria}")
        print(libreria)
def mostrar_libreria(libreria):
    for categoria,libros in libreria.items():
        print(f"categoria : {categoria}")
        for libro,detalles in libros.items():
            print(f"libro : {libro}")
            print(f"precio : {detalles['precio']}")
            print(f"cantidad : {detalles['stock']}")
detalles = {'precio':10,'stock':40}
agregar_libro(libreria,"Ficcion","mogli",detalles)

actualizar_stock(libreria,"Ficcion","mogli",20,80)
eliminar_libro(libreria,"Ficcion","mogli")

mostrar_libreria(libreria)