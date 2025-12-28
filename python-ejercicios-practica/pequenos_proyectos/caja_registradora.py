"""Simulador de Caja Registradora:
Descripción: Crea un programa que simule 
una caja registradora básica, donde puedas agregar productos,
calcular el total y aplicar descuentos."""





def agregar_producto_precio(lista_prodc,lista_precio,producto,precio):
    lista_prodc.append(producto)
    lista_precio.append(precio)

def eliminar_producto_precio(lista_prodc,lista_precio,producto,precio):
  
        indice = lista_prodc.index(producto)# encotramos el indice de lista_producto
        indice = lista_precio.index(precio)# encotramos el indice de lista_precio
        lista_prodc.pop(indice)# borramos el producto de la lista_producto
        lista_precio.pop(indice)# borramos el producto de la lista_precio
        
def calcular_descuento(lista_precio,descuento):
    
    suma_precio = sum(lista_precio)
    descuento_produc = suma_precio * descuento /100
    desc_total = suma_precio - descuento_produc
    return desc_total

def mostrar_listas(lista_product,lista_precio):
    print(lista_product,lista_precio)
    

def funcion_principal():
    print("\n Dada las siguientes opciones escoja la que mejor le convenga : ")
    print("\n 1: agregar producto y precio a la cesta")
    print("\n 2: eliminar producto de la cesta ")
    print("\n 3: calcular descuento del producto")
    print("\n 4: mostrar cesta de productos")
    print("\n 5: salir del programa")

    lista_produc = []
    lista_precio = []
    while True:
        try:
            opcion = int(input("\n ingrese la opcion deseada :"))
        except ValueError:
            print("\n no se aceptan caracteres vuelva a intentarlo")
            continue
        if opcion < 1 or opcion > 5:
                print("El numero ingresado no es valido, vuelve a intentarlo")
                continue
        if opcion == 1:
                producto = input("\n añada un producto a la cesta :")
                print(f"\n producto {producto} añadido a la cesta  :")
                precio = float(input("\n añada el precio para el producto :"))
                print(f"\n precio {precio} añadido a la cesta")
                agregar_producto_precio(lista_produc,lista_precio,producto,precio)

        elif opcion == 2:
            eliminar_prodc = input("\n ingrese el producto que desea eliminar :").lower().strip()
            eliminar_precio = float(input("\n ingrese el precio que desea eliminar :"))
            if eliminar_prodc and eliminar_precio :
                eliminar_producto_precio(lista_produc,lista_precio,eliminar_prodc,eliminar_precio)
                print(f"\n el producto {eliminar_prodc} y el precio correspondiente {eliminar_precio}")
                print("\n han sido eliminados")
            else:
                print( "el producto no se encuentra en la lista")
               
        elif opcion == 3:
            print("\n descuentos : 20% ,30% , 50%")
            respuesta = input("""\n desea realizar algun tipo de descuento: responda "si" o "no":""")
            if respuesta == "si":
                descuento = int(input("\n ingrese el tipo de descuento que desea :"))
                descuento_total = calcular_descuento(lista_precio,descuento)
                print(f"\n el valor de su cesta es de {descuento_total}")
            else:
                print("gracias")

        elif opcion == 4:
            if lista_produc:
                mostrar_listas(lista_produc,lista_precio)
                
            else:

                print("el producto no se encuentra en la lista")
               
                    
            
        else :
                print("\n gracias por comprar, que tenga un buen dia")
                break
            
        
funcion_principal()
