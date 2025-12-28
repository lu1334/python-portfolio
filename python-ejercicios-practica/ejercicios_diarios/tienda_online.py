
import json

def decorador(funcion):# decoramos las funciones para que el codigo sea mas legible y facil de seguir
    def envoltura(*args,**kwargs):
        print(f"-----funcion---{funcion.__name__}-----")
        resultado = funcion(*args,**kwargs)
        print(f"-----funcion---{funcion.__name__}---EJECUTADA--")
        return resultado
    return envoltura


class Producto:
    def __init__(self,identificador,nombre,color,talla):#esta clase solo se encarga de llevar los atributos del 
        #objeto producto
        self.identificador = identificador
        self.nombre = nombre
        self.color = color
        self.talla = talla

    def to_dict(self):
        return vars(self)
    
    @classmethod
    def from_dict(cls,datos):
        return cls(**datos)


    def __str__(self):
        return f"{self.nombre}\ncolor:{self.color}\ntalla:{self.talla}"# metodo encargado de mostrar losd prodcutos de manera
    #legible

    def guardar_archivo(self,archivo):
        with open(archivo,'w') as file:
            json.dump(self.to_dict(),file,indent=4)
    @classmethod
    def cargar_archivo(cls,archivo):
        with open(archivo,'r') as file:
            datos =json.load(file)
        return cls.from_dict(datos)
        

class AlmacenCentral:# esta clase es independiente al resto y solo lleva un control de sus propios producto
    def __init__(self):
        self.inventario_a_c = {}

    def agragar_producto_a_c(self,producto,precio,cantidad):
        if producto.identificador not in self.inventario_a_c:
            self.inventario_a_c[producto.identificador] = {'producto':producto,'precio':precio,'cantidad':cantidad}
        else:
            self.inventario_a_c[producto.identificador]['cantidad'] += cantidad

    

    def restar_cantidad(self,identificador,cantidad):
        detalles = self.inventario_a_c[identificador]
        detalles['cantidad'] -= cantidad
            

    @decorador
    def mostrar_inventario(self):# uso de decorador para documentar mejor los metodos segun se van ejecutando
        for identificador,detalles in self.inventario_a_c.items():
            print(f"id: {identificador}")
            print(f"producto: {detalles['producto']}")
            print(f"precio: {detalles['precio']}")
            print(f"cantidad: {detalles['cantidad']}")
            print("-"*30)
    
    
    
class AlmacenTienda:# la clase almacen-tienda se encarga de suministrar productos desde almacen central
    # manejara sus propias cantidades y tendra un dict propio  el cual es indenpendiente de almacen central
    def __init__(self):
        self.inventario_tienda = {}
    
    def validar_cantidad(self,producto,cantidad,almacen):
        return 0< cantidad <= almacen.inventario_a_c[producto.identificador]['cantidad']
    
    def agregar_prod_tienda(self,producto,precio,cantidad,almacen):
        if self.validar_cantidad(producto,cantidad,almacen):
            self.inventario_tienda[producto.identificador] = {'producto':producto,'precio':precio,'cantidad':cantidad}
            almacen.restar_cantidad(producto.identificador,cantidad)#resta la cantidad del almacen central
    
    def restar_cantidad_tienda(self,identificador,cantidad):
        if identificador in self.inventario_tienda:
            self.inventario_tienda[identificador]['cantidad'] -= cantidad
   
    @decorador
    def mostrar_almacen_tienda(self):
        for identificador,detalles in self.inventario_tienda.items():
            print(identificador)
            print(detalles['producto'])
            print(f"precio: {detalles['precio']}")
            print(f"cantidad: {detalles['cantidad']}")
            print("-"* 30)      
    def lista_nombres_prod_almacen(self):# este es el identificador del almacen, lo extraigo para
        return [identificador['producto'].nombre for identificador in self.inventario_tienda.values()]
        #poder utilizarlo en el metodo que interactua con el usuario( GESTORINVENTARIO)
#  class Usuario:
#     def __init__(self,nombre):
#         self.nombre = nombre
#         self.articulos_cesta = []# esta clase de momento no la necesitoo,no se que hare con ella aun
    

class Tienda:#clase tienda encargada de llevar el flujo de la tienda a traves de los prodcutos del almacen tienda
    #tambien tendra su propio dict que solo sera usado para realizr operaciones como agregar,calcular total
    #eliminar productos pero todo esto sin que afecte al inventario del almacen tienda exepto cuando vayamos a veder
    #el producto
    def __init__(self):
        self.carrito_compra = {}
    @decorador
    def agregar_productos_cesta(self,almacen_t,producto,cantidad):# funcion para agregar productos a la cesta de la compra
        if almacen_t.inventario_tienda:
            for identificador,detalles in almacen_t.inventario_tienda.items():
                if producto == detalles['producto'].nombre:
                    if identificador not in self.carrito_compra:
                       if 0 < cantidad <= detalles['cantidad']:
                           self.carrito_compra[identificador] = {'producto':detalles['producto'],'precio':detalles['precio'],'cantidad':cantidad}
                           print(f"producto {producto} añadido a la cesta")
                       else:
                           print(f"no tenemos stock suficiente del producto. pruebe una cantidad menor")
                    else:
                        self.carrito_compra[identificador]['cantidad'] += cantidad
        else:
            print("En estos momentos no tenemos stock de productos en nuestra tienda")


    def eliminar_producto_cesta(self,producto):#  funcio para eliminar solo productos de carrito_compra
        if not self.carrito_compra:
            print(f"el producto {producto} no se encuentra en su cesta")
            print("su cesta esta vacia,puede agregar productos desde el menu principal")
        else:
            for identificador,detalles in self.carrito_compra.items():
                if producto == detalles['producto'].nombre:
                    if identificador in self.carrito_compra:
                        break
            del self.carrito_compra[identificador]
            print(f"producto: {producto} eliminado de la cesta")


    def calcular_total_cesta(self):# calcular total de la cesta
        total = 0
        for detalles in self.carrito_compra.values():
            subtotal = detalles['cantidad']* detalles['precio']
            total += subtotal
        return total
        
    @decorador
    def mostrar_tienda(self):# esta funcion la usare para la cesta en realidad pero de moemnto la dejo aqui para
        #ir haciendo pruebas
        for identificador,detalles in self.carrito_compra.items():
            print(identificador)
            print(detalles['producto'])
            print(f"precio: {detalles['precio']}")
            print(f"cantidad: {detalles['cantidad']}")
            print("-"* 30)      
        print(f"TOTAL : {self.calcular_total_cesta()}")
        if not self.carrito_compra:
            print("en estos momentos no tiene articulos en su cesta")
    

    def ident_unic_carrito(self):# extraemos el identificador unico para mas facil manejo en el resto del 
        #codigo si necesitara usarlo nuevamente,podria usar una 'list conph.. pero use un bucle para no 
        #perder la costumbre
        detalles = []
        for identificador in self.carrito_compra.keys():
            detalles.append(identificador)
        return detalles


    def vender_producto(self,almacen,cantidad):#este metodo si que se encarga de interctauar con el almacen tienda,restando
        #la cantidad que haya tendido previamente almacenada en el carrito de la compra 
        #usando un instancia de almacen central acedemos a su metodo (restar_cantidad_tienda)y le pasamos como
        #parametros los productos y cantidades de nuestro carrito compra,luego limpiamos el dict
        if self.carrito_compra:
            for identificador,detalles in self.carrito_compra.items():
                if identificador in almacen.inventario_tienda:
                    detalles['cantidad']
                    almacen.restar_cantidad_tienda(identificador,detalles['cantidad'] )
                    print(" compra realizada con exito 🥳🥳")
                    print("a continuacion  se muestran los detalles de su compra :")
                    self.mostrar_tienda()
                    almacen.mostrar_almacen_tienda()
            self.carrito_compra.clear()
        else:
            print("no tiene productos en su cesta en estos momentos")


class GestorInventario:
    def menu_principal(self,tienda,almacen):
        while True:
            print("BIENVENIDO A NUESTRA TIENDA ONLINE\n")
            print("1- agregar productos al carrito")
            print("2- eliminar producto del carrito")
            print("3- ver carrito de la compra")
            print("4- realizar compra")
            print("5- salir del programa\n")
            try:
               opciones = int(input("ingrese una opcion (1-5): "))
               if  opciones < 1 or opciones > 5:
                   print("opcion no valida ingrese una opcion entre (1-5)")
                   
            except ValueError:
                print("no se permiten caracteres solo numeros (1-5)")
                continue
            if opciones == 1:
                producto = input("ingrese un producto: ").lower().strip()
                if producto not in almacen.lista_nombres_prod_almacen():
                    print(f"el producto {producto} no esta disponible")
                    continue
                cantidad = int(input("ingrese la cantidad: "))
                tienda.agregar_productos_cesta(almacen,producto,cantidad)

            elif opciones == 2:
                if not tienda.carrito_compra:
                    print("su cesta de la compra esta vacia,no tiene productos para eliminar")
                else:
                    producto = input("ingrese el producto que desea eliminar: ").lower().strip()
                    if isinstance(producto,int):
                        print(f"{producto} no es un caracter valido")
                    else:
                        tienda.eliminar_producto_cesta(producto)
            elif opciones == 3:
                tienda.mostrar_tienda()

            elif opciones == 4:
                tienda.vender_producto(almacen,cantidad)

            elif opciones == 5:
                print("gracias por visitarnos, feliz dia")
                break



producto_1 = Producto("01","camisa","azul","s")
producto_2 = Producto("02","pantalon","blanco","s")
producto_3 = Producto("03","gorra","negro","unica")


inventario ={}
almacen_central = AlmacenCentral()

almacen_central.agragar_producto_a_c(producto_1,10.00,25)
almacen_central.agragar_producto_a_c(producto_2,18.00,20)
almacen_central.agragar_producto_a_c(producto_3,15.00,10)

almacen_tienda = AlmacenTienda()
mi_tienda = Tienda()
inventario = {}

almacen_tienda.agregar_prod_tienda(producto_1,10.00,10,almacen_central)
almacen_tienda.agregar_prod_tienda(producto_2,10.00,8,almacen_central)
almacen_tienda.agregar_prod_tienda(producto_3,15.00,5,almacen_central)

gestor_inventario = GestorInventario()
gestor_inventario.menu_principal(mi_tienda,almacen_tienda)