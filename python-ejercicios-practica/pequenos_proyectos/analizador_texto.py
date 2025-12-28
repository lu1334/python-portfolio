""" Analizador de Texto:
Descripción: Desarrolla un programa que analice un texto
 ingresado por el usuario y devuelva estadísticas como número
de palabras, número de letras, frecuencia de cada letra, etc."""


def convertir_texto(texto_usuario):
    texto_dividido = texto_usuario.split()
    return texto_dividido

def contador_texto(dicc,texto_usuario,palabras,letras):
    contador_palabras = 0
    contador_letras = 0
    for palabras in texto_usuario:
        if palabras in texto_usuario:
            contador_palabras += 1
        for letras in palabras:
            if letras in palabras:
               contador_letras += 1
    dicc = {"palabras":contador_palabras,"letras":contador_letras}
    print(f"el texto {texto_usuario} tiene {contador_palabras} palabras y {contador_letras} letras")
    print(dicc)
    return contador_palabras,contador_letras

def diccionario_texto(dicc,texto_usuario):
    contador_palabra = 0
    contador_letra = 0
    for palabra in texto_usuario:
        if palabra in dicc:
            contador_palabra +=1
        else:
            contador_palabra = 1 # TODO ESTE EJERCICIO ESTA MAL ALGUN DIA VOLVERE A REVISARLO PERO HOY NO
        for letra in palabra:
            if letra in dicc:
                contador_letra += 1
            else:
                contador_letra = 1
        dicc = {palabra:contador_palabra,letra: contador_letra}
        print(f" este es el diccionario de letras y palabras {dicc}")
    return dicc
    
   
    
def diccionario_formateado(dicc,palabras,letras):
   if "palabras" in dicc:
       for palabras,cantidad in dicc[palabras].items():
           print(f"palabras : {palabras} veses {cantidad}")
   if "letras" in dicc:
       for letras,cantidad in dicc[letras].items():
           print(f"palabras : {letras} veses {cantidad}")
        
def funcion_pricipal():
    dicc = {}
    palabras = ""
    letras = ""
    
    while True:
        entrada_usuario =input( "\ningrese un texto para analizarlo : ")
        if entrada_usuario == "fin":
            break
        texto_dividido = convertir_texto(entrada_usuario)
        
        contador_texto(dicc,texto_dividido,palabras,letras)
        dicc = diccionario_texto(dicc,texto_dividido)
        
        
        
        
           
funcion_pricipal()
           
