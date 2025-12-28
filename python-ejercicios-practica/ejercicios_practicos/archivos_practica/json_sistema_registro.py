"""Ejercicio: Sistema de Registro de Contactos 📒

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

import json

archivo_contacto = "agenda_contacto.json"
datos = {}

def guardar_archivo(archivo_contacto,datos):
    with open(archivo_contacto,'w') as file:
        json.dump(datos,file,indent = 4)
        print(f"archivo {archivo_contacto} guardado con exito")
def leer_archivo(archivo_contacto):
    with open(archivo_contacto,'r') as file:
        datos = json.load(file)
        for contacto,item in datos.items():
            print(f"nombre {contacto}\ntelefono:{item['numero']}\ncorreo: {item['correo']}")
            print("")
    return datos
def agregar_contactos(datos,nombre,telefono,correo):
    if nombre not in datos:  
        datos[nombre]= {'numero':telefono,'correo':correo}
        print(f"contacto {nombre} agregado a la agenda")
        print(datos)
    else:
        datos[nombre]['telefono'] = telefono
        datos[nombre]['correo'] = correo
        print(f"datos del contacto {nombre} actualizados")


def eliminar_contacto(datos,nombre):
    if nombre in datos:
        del datos[nombre]
        print(f"contacto {nombre} eliminado")
        guardar_archivo(archivo_contacto,datos)
    else:
        print(f" nombre {nombre} no se encuentra en los contactos")
datos = leer_archivo(archivo_contacto)
agregar_contactos(datos,'sandy','655096980','sandy@salvaje')
agregar_contactos(datos,'yude','654544555','yude@lagorda')
agregar_contactos(datos,'mama','692820397','mama@querida')
guardar_archivo(archivo_contacto,datos)
leer_archivo(archivo_contacto)
eliminar_contacto(datos,'yude')
leer_archivo(archivo_contacto)