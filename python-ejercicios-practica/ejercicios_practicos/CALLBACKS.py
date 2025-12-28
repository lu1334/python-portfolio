""" Requisitos:
	1.	Define una función principal llamada gestionar_operacion(callback, a, b):
	•	callback: Será una función que realice una operación matemática (suma, resta, multiplicación, etc.).
	•	a y b: Serán los números sobre los que se ejecutará la operación.
	•	Dentro de esta función, llama al callback con a y b, y devuelve el resultado.
	2.	Crea varias funciones que representen operaciones matemáticas:
	•	Ejemplo: sumar(a, b), restar(a, b), multiplicar(a, b).
	3.	Haz que el usuario elija qué operación quiere realizar:
	•	Muestra un menú con opciones como: 
    
    1. Sumar
    2. Restar
    3. Multiplicar
    
    
	4.	Ejecuta la operación usando gestionar_operacion:
	•	Según la opción del usuario, selecciona el callback adecuado y 
    llama a gestionar_operacion con los números introducidos.
	5.	¡Sé creativo! Agrega validaciones para que no explote si el usuario pone mal los datos. 😅"""

def gestion_operaciones(callback,a,b):
    resultado = callback(a,b)
    return resultado

def sumar(num1,num2):
    return num1 + num2

def restar(num1,num2):
    return num1 - num2

def multiplicar(num1,num2):
    return num1+num2

def dividir(num1,num2):
        
    return num1 // num2

def principal():
    while True:
        print("Bienvenido al Gestor de Operaciones Matemáticas.")
        print("Elige una operación:")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4- dividir")
        print("5- salir del programa")
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion > 5 or opcion < 0:
                print("opcion no valida ingrese una opcion entre 1-3")
        
            
            if opcion == 1:
                numero1 = int(input("ingrese el primer numero :"))
                numero2 = int(input("ingrese el segundo numero :"))
                resultado = gestion_operaciones(sumar,numero1,numero2)
                print(f" el resultado de su operacion es {resultado}")

            if opcion == 2:
                numero1 = int(input("ingrese el primer numero :"))
                numero2 = int(input("ingrese el segundo numero :"))
                resultado = gestion_operaciones(restar,numero1,numero2)
                print(f" el resultado de su operacion es {resultado}")

            if opcion ==3:
                numero1 = int(input("ingrese el primer numero :"))
                numero2 = int(input("ingrese el segundo numero :"))
                resultado = gestion_operaciones(multiplicar,numero1,numero2)
                print(f" el resultado de su operacion es {resultado}")

            if opcion == 4:
                
                numero1 = int(input("ingrese el primer numero :"))
                if numero1 == 0:
                    print("el numero tiene que ser mayor que 0")
                    continue
                numero2 = int(input("ingrese el segundo numero :"))
                if numero2 == 0:
                    print("numero no valido")
                    continue
                resultado = gestion_operaciones(dividir,numero1,numero2)
                print(f" el resultado de su operacion es {resultado}")
            
            if opcion == 5:
                print("gracias por participar en el program ")
                break
        except ValueError:
            print("ingrese un numero valido (1-3) ")
   


principal()
