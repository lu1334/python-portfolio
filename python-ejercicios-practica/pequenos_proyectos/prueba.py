def decorador(funcion):
    def funcion_envoltura(*args,**kwargs):
        print(f" la suma de {args}")
        resultado = funcion(*args,**kwargs)
        print(f" es :{resultado} ")
        return resultado
    return funcion_envoltura

@decorador
def sumar_numeros(num1,num2):
    resultado = num1 + num2
    return resultado


while True:
    try:

        num1 = int(input(" ingrese un numero: "))
        num2 = int(input("ingrese el segundo numero: "))
        if num1 == 100:
            break
        resultado = sumar_numeros(num1,num2)
    except ValueError:
        print("no se aceptan caracteres")
   