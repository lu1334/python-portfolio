def validar_formulario(nombre,telefono,mail):
    if len(nombre) >= 3:
        print(f"nombre {nombre} valido")
    else:
        print(f" el nombre {nombre} no es valido")
    if len(telefono) == 9 and telefono.isdigit():
        print(f" numero de telefono : {telefono} valido")
    else:
        print(f" el numero de telefono introducido no es valido")
    correo_datos = False
    
    if "@" in mail and "." in mail:
            correo_datos = True
    if correo_datos == True:
        print(f"correo {mail} valido")
    else:
        print("correo no valido")
def principal():
    nombre = input("ingrese su nombre:")
    telefono = input("ingrese su numero de telefono:")
    mail = input("ingrese su correo electronico")
    validar_formulario(nombre,telefono,mail)
principal()