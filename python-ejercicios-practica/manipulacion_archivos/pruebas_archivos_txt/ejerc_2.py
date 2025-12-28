arch = "frases.txt"
with open(arch,"w") as file:
    file.writelines(["El código es poesía cuando funciona y un rompecabezas cuando no.\n"
		"Programar es convertir el café en código.\n"
		"Los errores no son fallos, son pasos hacia el aprendizaje\n"
		"Piensa como un usuario, pero codifica como un desarrollador.\n"
		"Un buen código es como un chiste: no necesita explicación. \n"])
contador = 0
with open(arch,"r") as file:
    for leer in file:
        print(leer.strip())
        contador += 1
print(contador)