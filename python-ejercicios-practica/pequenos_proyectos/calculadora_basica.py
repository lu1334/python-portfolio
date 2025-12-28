"""Descripción: Diseña una calculadora que realice operaciones
básicas como suma, resta, multiplicación y división.
Puedes ampliar con más funciones como exponenciación o cálculo de raíces.
Conceptos: Funciones, manejo de entrada del usuario, validación de datos."""





def operaciones_numeros(num1,num2):
    result_suma = num1 + num2
   
    result_resta = num1 - num2
   
    result_multi = num1 * num2
   
    result_divi = num1 / num2
  
    return result_suma, result_resta, result_multi, result_divi

print("===============================")
print("*********CALCULADORA***********")
print("===============================")

print("\n DADA LAS SIGUIENTES OPCIONES ESCOJA UNA PARA REALIZAR LA CORRESPONDIENTE OPERACION")

print("\n1: SUMAR")
print("\n2: RESTAR")
print("\n3: MULTIPLICAR")
print("\n4: DIVIDIR")
intentos = 0
while intentos < 5:
    try:

        opcion = int(input("\nescoja una de las siguientes opciones :"))
        if opcion < 1 or opcion > 4:
            print("numero no valido vuelva a intentarlo")
        if opcion == 1:
            num1_usu = int(input("\ningrese un numero : "))
            num2_usu = int(input("\ningrese el segundo numero : "))
            result_sumar,*_ = operaciones_numeros(num1_usu,num2_usu)#utlisamos "*","_"para selecionar solo
            print(f"el resultado es {result_sumar}")                #una del las variables de retorno, en este
                                                                 #caso la variable(res_suma)
        elif opcion == 2:
            num1_usu = int(input("\ningrese un numero : "))
            num2_usu = int(input("\ningrese el segundo numero : "))
            _,result_restar,*_ = operaciones_numeros(num1_usu,num2_usu)#en este caso lo mismo,podemos utilizar
            #solo el "_" pero el "*"elimina todo el resto de variables,que siguen detras
            # lo que permite capturar solo la variable de retorno "result_resta"
            print(f"el resultado es {result_restar}")
        elif opcion == 3:
            num1_usu = int(input("\ningrese un numero : "))
            num2_usu = int(input("\ningrese el segundo numero : "))
            _,_,result_multiplicar,*_ = operaciones_numeros(num1_usu,num2_usu)
            print(f"el resultado es {result_multiplicar}")

        elif opcion == 4:
           num1_usu = int(input("\ningrese un numero : "))
           num2_usu = int(input("\ningrese el segundo numero : "))
           if num2_usu <= 0:
               print("el numero ingresado no es valido vuelva a intentarlo")
               
           else:
               *_,result_dividir = operaciones_numeros(num1_usu,num2_usu)
               print(f"el resultado es {result_dividir}")

           
        intentos +=1
    except ValueError:
        print("no se aceptan caracteres tipo signos o letras vuelva a intentarlo")
    continue
   
# el uso de guion bajo y los "*" cada guion representa  una variable de la funcion,lo 
#cuando lo utilizamos estamos representando una variable de la funcion.
#el asterisco solo agrupa los valores en uno solo