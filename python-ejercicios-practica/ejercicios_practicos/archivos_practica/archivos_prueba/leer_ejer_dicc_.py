try:
    with open("archivo_ejer_dicc_libro.txt") as archivo:
        ejercicio_diccionario = archivo.read()
except FileNotFoundError:
        print("archivo no encontrado")
else:
    print(f"archivo {ejercicio_diccionario}")
inventario = {
    "Libro A": {"autor": "Autor A", "cantidad": 5, "precio": 10.0},
    "Libro B": {"autor": "Autor B", "cantidad": 3, "precio": 15.0},
    # Agrega más libros según el ejemplo
}

def decorador(funcion):
    def  envoltura(*args,**kwargs):
         print(f"\n**** funcion '{funcion.__name__ }' ****")
         funcion(*args,**kwargs)
         print(f" funcion *** '{funcion.__name__}' *** ejecutada")
    return envoltura

@decorador         
def agregar_libro(inventario,titulo,autor,cantidad,precio):
     sub_dicc_libro = inventario.setdefault(titulo,{'autor':autor,'cantidad':0,'precio':precio})
     sub_dicc_libro['cantidad'] += cantidad
     print(inventario)
@decorador     
def mostrar_inventario(inventario):
     for titulo,item in inventario.items():
          print(f"titulo: {titulo}\nautor: {item['autor']}\nstock: {item['cantidad']}\nprecio: {item['precio']} €")
          print("")
@decorador          
def eliminar_libro(inventario,libro):
     if libro in inventario:
          del inventario[libro]
          print(f"libro {libro} eliminado del inventario")
@decorador        
def actualizar_inventario(inventario,titulo,cantidad):
     if titulo in inventario:
          inventario[titulo]['cantidad'] += cantidad
          print(f"cantidad actualizada a {cantidad} cantidad total {inventario[titulo]['cantidad']}")
     else:
          print(f" el libro {titulo} no se encuentra en el inventario")
@decorador          
def calcular_valor_inventario(inventario):
     resultado = 0
     for _,item in inventario.items():
          resultado += item['precio'] * item['cantidad']
     print(f"el valor total  del inventario es {resultado} €")
     return resultado
agregar_libro(inventario,"Libro C","sandy",5,10)
agregar_libro(inventario,"Libro D","yude",4,11.00)
agregar_libro(inventario,"Libro F","maritza",6,8.00)
eliminar_libro(inventario,"Libro A")
actualizar_inventario(inventario,'Libro C',20)
total_inventario = calcular_valor_inventario(inventario)
mostrar_inventario(inventario)
