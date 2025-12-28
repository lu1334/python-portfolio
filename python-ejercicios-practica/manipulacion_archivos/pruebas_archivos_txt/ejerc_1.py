with open("archivo_1.txt","w")as file:
    file.write("""Hola, Sandy.
Esto es un archivo de prueba.
Espero que aprendas gestión de archivos.""")
contador = 0   
with open("archivo_1.txt","r")as file:
    for leer in file:
        contador += 1
        print(leer.strip().upper())
    print(f"el archivo tiene {contador} lineas ")

    
