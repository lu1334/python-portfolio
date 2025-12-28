archivo = "arch.txt"

datos = """ 1.	Escribir tu código en VS Code.
	2.	Copiar y pegarlo en CodePen para probarlo.
	3.	Subir archivos a un servidor externo y vincularlos en CodePen. """

with open(archivo,"w") as file:
    file.write(datos)

with open(archivo,"r") as file:
    contador = 0
    for i in file:
        for j in i:
           if "1" in j:
                contador +=1
        print(i.strip())
    print(f"esto es un contador {contador}")