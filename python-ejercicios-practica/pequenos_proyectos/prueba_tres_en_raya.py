import numpy as np
import random

# Inicializar el tablero de juego
cuadrado = np.array([["_", "_", "_"], ["_", "_", "_"], ["_", "_", "_"]])

def mostrar_cuadrado(cuadrado):
    for fila in cuadrado:
        print(" ".join(fila))
    print(30 * "_")

def jugada_usuario(cuadrado, fila, columna):
    if cuadrado[fila, columna] == "_":
        cuadrado[fila, columna] = "X"
        mostrar_cuadrado(cuadrado)
        return True
    else:
        print("Jugada no válida, vuelve a intentarlo.")
        return False

def jugada_ordenador(cuadrado):
    while True:
        fila = random.randint(0, 2)
        columna = random.randint(0, 2)
        if cuadrado[fila, columna] == "_":
            cuadrado[fila, columna] = "O"
            mostrar_cuadrado(cuadrado)
            break

def verificar_ganador(cuadrado, jugador):
    # Verificar filas, columnas y diagonales
    for i in range(3):
        if all(cuadrado[i, :] == jugador) or all(cuadrado[:, i] == jugador):
            return True
    if all(np.diag(cuadrado) == jugador) or all(np.diag(np.fliplr(cuadrado)) == jugador):
        return True
    return False

def principal():
    turno = random.choice(["usuario", "ordenador"])
    print(f"Comienza el juego. Turno inicial: {turno}")
    intentos = 0

    while intentos < 9:
        if turno == "usuario":
            while True:
                try:
                    usuario_fila = int(input("Ingresa el número de fila (0, 1 o 2): "))
                    usuario_columna = int(input("Ingresa el número de columna (0, 1 o 2): "))
                    if usuario_fila in [0, 1, 2] and usuario_columna in [0, 1, 2]:
                        if jugada_usuario(cuadrado, usuario_fila, usuario_columna):
                            if verificar_ganador(cuadrado, "X"):
                                print("¡Felicidades! Has ganado.")
                                return
                            turno = "ordenador"
                            intentos += 1
                            break
                        else:
                            continue
                    else:
                        print("Entrada no válida. Ingresa números entre 0 y 2.")
                except ValueError:
                    print("Entrada no válida. Por favor, ingresa números enteros.")
        else:
            print("Turno del ordenador.")
            jugada_ordenador(cuadrado)
            if verificar_ganador(cuadrado, "O"):
                print("El ordenador ha ganado.")
                return
            turno = "usuario"
            intentos += 1

    print("El juego ha terminado en empate.")

# Iniciar el juego
principal()