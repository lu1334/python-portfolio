""" Objetivo: Simula un carrito de compras en una tienda en línea:

Agregar productos al carrito (nombre, cantidad, precio).
Eliminar productos del carrito.
Calcular el total del carrito.
Mostrar el resumen del carrito con el total a pagar.
 """

def agregar_articulos(dicc,articulo,cantidad,precio):
   if articulo not in  dicc:
       dicc[articulo] = {"cantidad" : cantidad, "precio": precio}
   else:
       dicc[articulo]["cantidad"] += cantidad
   return dicc

def eliminar_productos(dicc,articulos):
    if articulos in dicc:
        del dicc[articulos]
        print(f"{articulos} eliminado de la cesta")
    else:
        print("el articulo no se encuentra en la cesta")

def calcular_total(dicc):
    print(dicc)
    suma_total = 0
    for claves,valores in dicc.items():
        suma_total += valores["cantidad"] * valores["precio"]
        print(f"{claves}:")
        print(f"""cantidad: {valores["cantidad"]}""")
        print(f"""precio : {valores["precio"]}""")
        print("")
    print(f"la suma total de los articulos es {suma_total}")
    return suma_total

def mostrar_dicc(dicc):
    print(dicc)

def funcion_principal():
    print("\n Dada las siguientes opciones escoja la que mejor le convenga : ")
    print("\n 1: agregar producto y precio a la cesta")
    print("\n 2: eliminar producto de la cesta ")
    print("\n 3: calcular total del producto")
    print("\n 4: mostrar cesta de productos")
    print("\n 5: salir del programa")
    
    dicc = {}
    while True :
        try:
            opcion = int(input("ingrese una de las siguientes opcione :"))
        except ValueError:
            print("ingrese un numero no se aceptan caracteres")
            continue
        if opcion == 1:
            articulo = input("ingrese el articulo que desea agregar a la cesta :")
            cantidad = int(input("ingrese la cantidad :"))
            precio = float(input("ingrese el precio"))
            
            agregar_articulos(dicc,articulo,cantidad,precio)
            mostrar_dicc(dicc)
        
        if opcion == 2:
            eliminar = input("ingrese el articulo que desea eliminar : ")
            eliminar_productos(dicc,eliminar)
            mostrar_dicc(dicc)
            
        if opcion == 3 :
            if dicc:
                calcular_total(dicc)
            else:
                print("no tiene articulos en su sesta")
        
        if opcion == 4:
            mostrar_dicc(dicc)

        if opcion == 5:
            print("gracias por su visita")
            break




funcion_principal()

