""" Requerimientos:
	1.	Clase Producto:
	•	Atributos:
	•	id_producto: Identificador único del producto.
	•	nombre: Nombre del producto.
	•	precio: Precio por unidad.
	•	stock: Cantidad disponible en inventario.
	•	Métodos:
	•	__str__: Muestra la información del producto de forma legible.
	2.	Clase Tienda:
	•	Atributos:
	•	productos: Una lista de objetos de tipo Producto.
	•	Métodos:
	•	añadir_producto(producto): Añade un producto a la tienda si no existe otro con el mismo id_producto.
	•	mostrar_productos(): Muestra todos los productos disponibles.
	•	actualizar_stock(id_producto, nueva_cantidad): Actualiza el stock de un producto dado su id_producto.
	•	calcular_valor_inventario(): Calcula y retorna el valor total del inventario (precio * stock de cada producto).
	3.	Clase principal:
	•	Crea una instancia de Tienda.
	•	Añade al menos 3 productos.
	•	Muestra los productos disponibles.
	•	Actualiza el stock de un producto.
	•	Calcula el valor total del inventario. """

class Producto:
    def __init__(self,id_producto,nombre,precio,stock):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio= precio
        self.stock= stock

    def __str__(self):
        return f"{self.id_producto},{self.nombre},{self.precio},{self.stock}"
    
class Mensaje:

    @staticmethod   
    def mensaje(mensaje):
        print(f"INFO:{mensaje}")

class Tienda:
    def __init__(self):
        self.lista_tienda = []

    def añadir_producto_tienda(self,producto):
        if producto not in self.lista_tienda:
            self.lista_tienda.append(producto)

            
class Gestor_tienda:
    def __init__(self):
        self.lista_gestor = []

    def buscar_producto(self,tienda,identificador):
       prod_encontrado = next((p for p in tienda.lista_tienda if identificador == p.id_producto),None)
       return prod_encontrado
    
    def buscar_producto_gestor(self,identificador):
        return any(identificador==i.id_producto for i in self.lista_gestor)
    
    def añadir_producto(self,tienda,identificador):
        producto = self.buscar_producto(tienda,identificador)
        if not producto:
            Mensaje.mensaje(f"el producto con identificador {identificador} no ha sido encontrado")
            return
        if producto in self.lista_gestor:
            Mensaje.mensaje(f" el producto {producto.nombre} ya se encuentra en la lista")
            return
        self.lista_gestor.append(producto)
        Mensaje.mensaje(f"producto {producto.nombre} añadido con exito")

    def mostrar_productos(self):
        if self.lista_gestor:
            for producto in self.lista_gestor:
                Mensaje.mensaje(f" lista: {producto}")
        else:
            Mensaje.mensaje("No existen productos para mostrar en estos momentos")
        

    def actualizar_stock(self,tienda,identificador,nuevo_stock):
        producto = self.buscar_producto(tienda,identificador)
        if not producto:
            Mensaje.mensaje(f"producto no encontrado")
            return
        producto.stock = nuevo_stock
        Mensaje.mensaje("stock actualizado con exito")

    def eliminar_producto(self,identificador,tienda):
        producto = self.buscar_producto(tienda,identificador)
        if producto:
            self.lista_gestor.remove(producto)
            Mensaje.mensaje(f"el producto {producto.nombre} con identificador {identificador} eliminado con exito")
            return
        print(f"el producto con identificador {identificador} no ha sido encontrado")



class Menu:
    def menu_tienda(self):
        print("Menu")
        print("1- añadir producto")
        print("2- actualizar stock")
        print("3- eliminar producto")
        print("4- mostrar producto")
        print("5- salir del programa")

    def gestor_menu(self,tienda,gestor_tienda):
        while True:
            self.menu_tienda()
            try:
                opcion = int(input("ingrese una de las siguientes opciones 1-5 : " ))
                if opcion < 0 or opcion > 5:
                    Mensaje.mensaje("ingrese una opcion valida entre 1-5")
                if opcion == 1:
                    identificador = int(input("ingrese el identificador del producto : "))
                    gestor_tienda.añadir_producto(tienda,identificador)

                if opcion == 2:
                    identificador = int(input("ingrese el identificador del producto"))
                    producto = gestor_tienda.buscar_producto_gestor(identificador)
                    if producto:
                        nuevo_stock = int(input("ingrese nueva cantidad para el stock"))
                        gestor_tienda.actualizar_stock(tienda,identificador,nuevo_stock)
                    else:
                        Mensaje.mensaje(f"el producto con el identificador {identificador} no ha sido encontrado")
                        continue

                if opcion ==3:
                    identificador = int(input("ingrese el identificador del producto"))
                    if gestor_tienda.buscar_producto_gestor(identificador):
                        gestor_tienda.eliminar_producto(identificador,tienda)

                if opcion == 4:
                    gestor_tienda.mostrar_productos()

                if opcion == 5:
                    Mensaje.mensaje("gracias por participar")
                    break

            except ValueError:
                Mensaje.mensaje("ingrese una opcion valida (numero)")
        
        

        

            


    

        
        
producto_1 = Producto(1,'manzana',2.00,10)
producto_2 = Producto(2,'pera',3.00,15)
producto_3 = Producto(3,'limon',5.00,25)

mi_tienda = Tienda()

mi_tienda.añadir_producto_tienda(producto_1)
mi_tienda.añadir_producto_tienda(producto_2)
mi_tienda.añadir_producto_tienda(producto_3)

mi_gestor = Gestor_tienda()
# mi_gestor.añadir_producto(mi_tienda,1)
# mi_gestor.añadir_producto(mi_tienda,2)
# mi_gestor.añadir_producto(mi_tienda,1)
# mi_gestor.añadir_producto(mi_tienda,1)
# mi_gestor.actualizar_stock(mi_tienda,1,20)
# mi_gestor.mostrar_productos()
principal = Menu()
principal.gestor_menu(mi_tienda,mi_gestor)