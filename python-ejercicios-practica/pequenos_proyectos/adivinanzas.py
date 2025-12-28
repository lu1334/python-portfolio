""" Juego de Adivinanza:
Descripción: Crea un juego donde el programa genere un número aleatorio
y el usuario tenga que adivinarlo. Incluye pistas como "más alto" o "más bajo".
Conceptos: Uso de bucles, condicionales, generación de números aleatorios. """

import random


def numero_aletorio(numero):
    numero = random.randint(1,220)
    return numero
print("======================================")
print("BIENVENIDO AL JUEGO DE LA ADIVINANZA")
print("======================================")

print("** INTENTA ADIVINAR EL NUMERO**")
num_aleatorio = 0
intentos = 5
num_adiv = numero_aletorio(num_aleatorio)
while intentos<= 5 and intentos > 0:
    try:
        numero = int(input("ingrese un numero :"))
        if numero < 0:
            print("el numero no es valido")
        if numero > num_adiv:
            print(f"el numero {numero} es mayor")
           
        elif numero < num_adiv:
            print(f"el numero {numero} es menor")
           
        else:
            print("felicidades a adivinado el numero")
            break
        intentos -= 1
    except ValueError:
        print("solo se aceptan numeros no letras ni caracteres")

    print(f"quedan {intentos} intentos")
    continue

if intentos == 0:
    print(f"lo siento no has adivinado el numero,el numero era el {num_adiv}")   
 
