
def escribir_archivo(archivo,texto):
    try:
        with open(archivo,"w") as file:
            file.write(texto)
    except FileNotFoundError:
        print(f"archivo '{archivo}' no se encuentra")


def lee_archivo(archivo):
    try:
        with open(archivo,"r") as file:
            print(file.read())
    except FileNotFoundError:
        print(f"archivo '{archivo}' no se encuentra")

def añadir_texto(archivo,add_texto):
    try:
        with open(archivo,"a") as file:
            file.write(add_texto)
    except FileNotFoundError:
        print(f"archivo '{archivo}' no se encuentra")

def contar_palabras(texto,palabra):
    conteo_palabra = texto.count(palabra)
    
    return conteo_palabra


primer_archivo = "1er_archivo.txt"# este es el nombre del archivo que lo almacenare en esta variable

texto_a_pasar = """•	Cuando usas una variable para almacenar el nombre del archivo,
                        como en nombre_archivo = "mi_archivo.txt", esa variable actúa como referencia para crear,
                        leer o escribir en el archivo.
                    •	Al llamar a open(nombre_archivo, "w"),
                         Python usará el valor de nombre_archivo ("mi_archivo.txt") para crear el archivo.
                    2.	Búsqueda y Modificación del Archivo:
                    •	Siempre que quieras abrir, leer o modificar ese archivo,
                        simplemente usas la misma variable. Python buscará el archivo usando
                        el nombre que contiene la variable.
                    •	Si en algún momento deseas cambiar el nombre del archivo,
                        solo necesitas cambiar el valor de la variable nombre_archivo,
                        y tu código se actualizará automáticamente para trabajar con el nuevo archivo."""
nuevo_texto ="\n Esto es un texto nuevo que añado al archivo"
escribir_archivo(primer_archivo,texto_a_pasar)
añadir_texto(primer_archivo,nuevo_texto)
lee_archivo(primer_archivo)
palabra = "variable "
total_palabra = contar_palabras(texto_a_pasar,palabra)
print(f"la palabra {palabra} aparece {total_palabra} veses en el texto")