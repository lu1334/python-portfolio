import json
""" Imagina que estás trabajando en un sistema de inventario para una librería
pero esta vez debes guardar el inventario en un archivo 
para que los datos persistan cada vez que el programa se ejecuta.
El inventario debe almacenarse en un archivo de texto (inventario.txt)
de modo que contenga el título del libro, autor, cantidad disponible y precio por unidad.

Funcionalidades

	1.	Agregar libro al archivo: Si el libro no existe, agrégalo al archivo inventario.txt.
	2.	Actualizar cantidad: Si el libro ya existe, permite actualizar su cantidad en el archivo.
	3.	Eliminar libro: Si el libro ya no está disponible (cantidad = 0), debería eliminarse del archivo.
	4.	Consultar el valor total: Calcula el valor total de todos los libros en el archivo. """

def decorador(funcion):
    def envoltura(*args,**kwargs):
        print(f"======{funcion.__name__}=====")
        resultado =funcion(*args,**kwargs)
        print(f"======{funcion.__name__}===== EJECUTADA")
        return resultado
    return envoltura
@decorador
def guardar_archivo(archivo,datos):
    with open(archivo,"w") as file:
        json.dump(datos,file,indent=4)
        print(f"archivo {archivo} agregado con exito")

@decorador
def cargar_archivo(archivo):
    datos = {}
    try:
        with open(archivo,"r") as file:
            datos = json.load(file)
    except FileNotFoundError:
            print(f"archivo {archivo} no encontrado ")
    else:
        print(datos)
    return datos
@decorador
def actualizar_cantidad(datos,libro,cantidad):
     if libro in datos:
          datos[libro]['cantidad'] += cantidad
     else:
        datos[libro] = {'cantidad': cantidad}
@decorador
def eliminar_libro(datos,libro):
    if libro in datos and datos[libro]['cantidad'] == 0:
        del datos[libro]
        print(f"libro {libro} eliminado del inventario")
    else:
        print(f" el libro {libro} no existe")
@decorador
def calcular_valor_total(datos):
    valor_total = sum(detalles['precio']* detalles['cantidad'] for  detalles in datos.values())
    return valor_total
@decorador
def agregar_libro(datos,libro,precio,cantidad):
    datos.setdefault(libro,{'precio':precio,'cantidad':cantidad})
    print(f"libro {libro} agregado")
@decorador
def principal():
    archivo = None
    datos = {
              "el padrino":{"precio":1.20,"cantidad":20},
              "platero y yo":{"precio":1.50,"cantidad":10},
              "naranja letal":{"precio":3.00,"cantidad":30}
              }
    while True:
        print("  MENU PRINCIPAL  ")
        print("1- guardar archivo ")
        print("2- mostrar archivo ")
        print("3- actualizar cantidad ")
        print("4- agregar libro")
        print("5- eliminar libro")
        print("6- calcular valor total")
        print("7- salir del programa")
        try:
            opcion = int(input("ingrese una opcion :"))
            if opcion < 1 or opcion > 7:
                print("la opcion indicada no exite")
                continue
        except ValueError:
            print("no se aceptan caracteres")
            continue

        if opcion == 1:
            archivo = input("ingrese un nombre para el archivo :").lower().strip()
            guardar_archivo(archivo,datos)

        elif opcion == 2:
            archivo = input(" ingrese nombre del archivo que desea visitar :").lower().strip()
            if archivo:
                cargar_archivo(archivo)

            else:
                print(f"el archivo {archivo} no se encuentra")
        
        elif opcion == 3:
            libro = input("ingrese el nombre del libro :").lower().strip()
            if libro in datos:
                cantidad = int(input("ingrese cantidad a actualizar :"))
                actualizar_cantidad(datos,libro,cantidad)
                archivo = input("nombre del archivo donde desea guardar los cambios :").lower().strip()
                if archivo:
                    guardar_archivo(archivo,datos)
                else:
                    print(f" el archivo {archivo} no existe")
            else:
                libro = input("ingrese nombre para el libro :").lower().strip()
                precio = float(input("ingrese el precio :"))
                cantidad = int(input("ingrese la cantidad :"))
                agregar_libro(datos,libro,precio,cantidad)
                print(f"el libro {libro} se ha agregado al  inventario ya que no existia")
                archivo = input("ingrese el nombre del archivo donde desea guardar los cambios :").lower().strip()
                if archivo:
                    guardar_archivo(archivo,datos)
                else:
                    print("el archivo no existe...")

        elif opcion == 4:
                libro = input("ingrese nombre para el libro :").lower().strip()
                if libro not in datos:
                    precio = float(input("ingrese el precio :"))
                    cantidad = int(input("ingrese la cantidad :"))
                    agregar_libro(datos,libro,precio,cantidad)
                    archivo = input(" ingrese nombre del archivo :").lower().strip()
                    guardar_archivo(archivo,datos)
                    print(f"el libro {libro} se ha agregado al  inventario ")
                else:
                    print(f" el libro {libro} ya existe en el inventario")
        
        elif opcion == 5:
            libro_delete = input("ingrese el libro que desea eliminar : ").lower().strip()
            if libro_delete in datos:
                eliminar_libro(datos,libro_delete)
                archivo = input(" ingrese el nombre del archivo para reflejar los cambios").lower().strip()
                guardar_archivo(archivo,datos)
            else:
                print("el libro no se encuentra en el inventario")

        elif opcion == 6:
            valor_total = calcular_valor_total(datos)
            print(f"el valor total del inventario es {valor_total}")


        elif opcion == 7:
            print("fin del programa")
            break
principal()