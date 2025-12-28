""" Ejercicio: Sistema de Registro de Contactos 📒

Imagina que estás creando un sistema para almacenar y gestionar una lista de contactos
. Cada contacto tiene la siguiente información:

	•	Nombre: El nombre completo del contacto.
	•	Teléfono: Número de teléfono.
	•	Correo: Dirección de correo electrónico.

Funcionalidades del Programa

	1.	Agregar contacto: Si el contacto no existe, agrégalo al archivo.
	2.	Actualizar contacto: Si el contacto ya existe, 
    permite actualizar su número de teléfono y correo electrónico.
	3.	Eliminar contacto: Si deseas eliminar un contacto, debería eliminarse del archivo.
	4.	Consultar contactos: Muestra todos los contactos almacenados en el archivo.
	5.	Buscar contacto por nombre: Permite buscar un contacto específico por su nombre
      y mostrar su información.
 """
archivo_txt = "libreta_de_contactos.txt"
def guardar_archivo(archivo_txt,nombre,telefono,mail):
    with open(archivo_txt,"w") as archivo:
        archivo.write(f"{nombre},{telefono},{mail}\n")
        print(f"{nombre}, telefono: {telefono}, correo: {mail}\n ")
        
def leer_archivo(archivo_txt):
	with open(archivo_txt,'r') as archivo:
		for lines in archivo:
			nombre,telefono,correo = lines.strip().split(',')
			print(nombre,telefono,correo)

def borrar_contacto(archivo_txt,nombre_eliminar):
	contactos = []
	with open(archivo_txt,'r') as file:
		for nomb in file:
			nombre,telefono,mail = nomb.strip().split(',')
			if nombre != nombre_eliminar:
				contactos.append(f"{nombre},{telefono},{mail}")
	with open(archivo_txt,'w') as file:
		for contacto in contactos:
			file.write(contacto+ "\n" )
    
	

borrar_contacto(archivo_txt,'675382848')
leer_archivo(archivo_txt)
                
   