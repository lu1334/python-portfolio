gatos = ["sofia","minino","lucas"]

with open("gatos.txt","w") as archivo:
    for nombre in gatos:
        archivo.write(nombre + "\n")

perros = ["samara","jony","snoopy"]
with open("perros.txt","w") as archivo:
    for perro in perros:
        archivo.write(perro + "\n")

import os
if os.path.exists("gatos"):
    os.remove("gatos")
    print(f"archivo {gatos} eliminado")

if os.path.exists("nombres_gatos"):
    os.remove("nombres_gatos")
    print(f"archivo  eliminado")

animales = ("camello","girafa","elefante","mono")

with open("animales.txt","w") as archivo:
    for animal in animales:
        archivo.write(animal +"\n")
try:

    if os.path.exists("animal.txt"):
        os.remove("animal.txt")
except FileNotFoundError:
    print("nombre no encontrado")
else:
    print("eliminado")
