""" JUEGO DE PENSAR UN NUMERO """

def sumar_numero(numero,numero_usuario):
    numero += numero_usuario
    return numero
   
def restar_numero(numero,numero_usuario):
     numero_usuario = int(input("ingresa la cantidad que quieres restar :"))
     numero -= numero_usuario
     return numero

    
def mostrar_resultado(numero):

    print(f"EL RESULTADO AL NUMERO QUE PENSASTES ES {numero}")

def funcion_principal():
    print("============================================")
    print("""BIENVENIDA AL JUEGO: "PIENSA UN NUMERO" """)
    print("============================================")
    print("")
    print(" piensa un numero y dada las siguientes opciones escoja una\n")
    print("opcion 1: SUMAR\n")
    print("opcion 2: RESTAR\n")
    print(" opcion 3: RESTAR TODO AL NUMERO QUE TENIAS PENSADO\n")
    numero = 0
    
    while True:
            try:
            
                opcion = int(input("ingresa la opcion deseada :"))
                if opcion == 1:
                    numero_usuario = int(input("ingresa la cantidad que quieres sumar :"))
                    numero = sumar_numero(numero_usuario,numero)

                if opcion == 2:
                    numero = restar_numero(numero,numero_usuario)
    
                if opcion == 3:
                   mostrar_resultado(numero)
                   break
            except ValueError:

                print("numero no valido vuelva a inttentarlo")
            continue
                
            
            

juego = funcion_principal()


        
            
