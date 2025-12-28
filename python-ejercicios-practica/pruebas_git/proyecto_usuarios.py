import json

def decorador(funcion): # decorador para tener mas claridad en las funciones que se van ejecutando
    def envoltura(*args,**kwargs):
        print(f"🚀 funcion-- {funcion.__name__}--- ejecutandose")
        resultado = funcion(*args,**kwargs)
        print(f" funcion --- {funcion.__name__} --- EJECUTADA  🦾\n")
        return resultado
    return envoltura


class Usuario:
    def __init__(self,id_usuario,nombre,estado = False):

        self.id_usuario = id_usuario
        self.nombre = nombre
        self.estado = estado
        self.dict_tareas = {} 
    def __str__(self):
        return f"id: {self.id_usuario}\nombre: {self.nombre}"
    
    def descripcion_estado(self):
        return "completada" if self.estado else "pendiente"
    
    
class Mensaje:
    
    @staticmethod
    def mensaje(mensaje):
        texto = f"[INFO]: {mensaje}"
        print(texto)
        return texto
    
class GestorTareasUsuario:# esta clase se encargara de getionar y validar al usuario y sus tareas

    @decorador
    def validar_usuario_inscrito(self,inscribir):#metodo reutilisable, para validar usuario
        usuario = input("ingrese su nombre de usuario: ")
        nombre = next((u for u in inscribir.usuarios_inscritos.values() if usuario == u.nombre),None)
        if not nombre:
            Mensaje.mensaje(f"usuario '{usuario}' no encontrado")
            return None
        Mensaje.mensaje(f"USUARIO {usuario} VALIDADO CON EXITO")
        return nombre
    

    @decorador
    def validar_tarea_catalogo(self,gc_tarea):#metodo reutilisable, para validar la tarea ingresada
        identificador = input("ingrese el identificador de su tarea: ")
        tarea = next((t for t in gc_tarea.catalogo_tareas if identificador == t.id_tarea),None)
        if not tarea:
            Mensaje.mensaje(f"tarea '{identificador}' no encontrada")
            return None
        Mensaje.mensaje(f"IDENTIFICADOR {identificador} VALIDADA CON EXITO")
        return tarea
    

    @decorador
    def añadir_tarea_usuario(self,tarea,usuario):
        if tarea.id_tarea not in usuario.dict_tareas:
            usuario.dict_tareas[tarea.id_tarea] = {'tarea':tarea,'estado':usuario.descripcion_estado()}
            Mensaje.mensaje(f"tarea {tarea.nom_tarea} añadida ")
        else:
            Mensaje.mensaje(f"la tarea {tarea.nom_tarea} ya se encuentra en la agenda del usuario {usuario.nombre}")

    @decorador
       
    def completar_tarea(self,tarea,usuario):
        if tarea.id_tarea in usuario.dict_tareas:
            if not usuario.estado:
                usuario.estado = True
                usuario.dict_tareas[tarea.id_tarea]['estado'] = usuario.descripcion_estado()
                Mensaje.mensaje(f"tarea {tarea.nom_tarea} completada con exito")
            else:
                Mensaje.mensaje(f"la tarea {tarea.nom_tarea} ya ha sido completada. Añada otra tarea para completar")
        else:
            Mensaje.mensaje(f"la tarea {tarea.nom_tarea} no esta asignada al usuario {usuario.nombre}")

      

    @decorador
    def mostrar_tarea(self,usuario):
        if not usuario.dict_tareas:
            Mensaje.mensaje("No tiene tareas en estos momentos")
        else:
            for ident,detalles in usuario.dict_tareas.items():
                Mensaje.mensaje(f"id: {ident}")
                Mensaje.mensaje(f"tarea: {detalles['tarea']}\nestado: {detalles['estado']}")
        
        
            

    @decorador
    def eliminar_tarea_usuario(self,tarea,usuario):
        if tarea.id_tarea in usuario.dict_tareas:
            usuario.dict_tareas.pop(tarea.id_tarea)
            Mensaje.mensaje(f"la tarea '{tarea.nom_tarea}' ha sido eliminada del usuario {usuario.nombre}")
        else:
            Mensaje.mensaje("no tiene tareas para eliminar")
    @decorador
    def guardar_archivo(self,tarea,archivo):
        with open(archivo,'w',encoding= 'utf-8') as file:
            json.dump(tarea.to_dict(),file,indent=4)
            Mensaje.mensaje(f"archivo {archivo} guardado con exito")

class Tareas:# objeto tarea,podra ser usado por varios usuarios sin ser manipulado
    def __init__(self,id_tarea,nom_tarea,descripcion):

        self.id_tarea = id_tarea
        self.nom_tarea = nom_tarea
        self.descripcion = descripcion
        

    def __str__(self):
        return f"id: {self.id_tarea}\nnombre: {self.nom_tarea}\ndescripcion: {self.descripcion}"
    
    def to_dict(self):
        return vars(self)# este metodo convierte el objeto en un diccionario
    
    @classmethod
    def from_dict(cls,datos):# este metodo extraer del diccionario, luego lo usamos para reconstruir el objeto nuevamente
        return cls(**datos)
    

    
class InscribirUsuario:# esta clase se encaraga solo de la inscripcion del usuario en el programa
    def __init__(self):
        self.usuarios_inscritos = {}

    def inscribir_usuarios(self,usuario):
        if usuario.id_usuario not in self.usuarios_inscritos:
            self.usuarios_inscritos[usuario.id_usuario] = usuario
            Mensaje.mensaje(f"usuario {usuario.nombre} inscrito con exito")
        else:
            Mensaje.mensaje(f"el usuario {usuario.nombre} ya se encuentra en la base de datos")

    def eliminar_usuario(self,usuario):
        if usuario.id_usuario in self.usuarios_inscritos:#pendiente de probar con la validacion de usuario
            self.usuarios_inscritos.pop(usuario.id_usuario)
            Mensaje.mensaje(f"usuario {usuario.id_usuario} eliminado ")
        else:
            Mensaje.mensaje(f"el usuario {usuario.nombre} no ha sido encontrado el sistema")


class GestorCatalogoTareas:#solo se encargara de gestiornar el catalogo x 
                        #lo tanto independiente al resto del programa
    def __init__(self):
        self.catalogo_tareas = []
        
    @decorador
    def agregar_catalogo(self,tarea):# este metodo su unica funcion es agregar tareas al catologo
                                     #las cuales serviran luego como menu para que el usuario 
                                     # pueda intereactuar con ellas
        if tarea not in self.catalogo_tareas:
            self.catalogo_tareas.append(tarea)
            Mensaje.mensaje(f"tarea {tarea.nom_tarea} añadida al catalogo")
        else:
            Mensaje.mensaje(f"la tarea {tarea.nom_tarea} ya se encuentra en el catalogo")
        

    @decorador
    def eliminar_tarea(self,tarea):# este metodo solo se encargara de eliminar las teras del catologo
                                   #esta pensado para ser usado solo por el desarrollador no por el usuario
        if tarea in self.catalogo_tareas:
            self.catalogo_tareas.remove(tarea)
            Mensaje.mensaje(f"tarea {tarea.nom_tarea} eliminada ")
        
    @decorador
    def mostrar_catalogo(self):# muestras las tareas que han sido añadidas al catalogo 
        if self.catalogo_tareas:
            for tarea in self.catalogo_tareas:
                print(tarea)
                print("_"*30)
        else:
           Mensaje.mensaje("en estos momentos el catalogo no tiene tareas para mostrar")
    

class MenuPrincipal:
    @staticmethod
    def menu(gc_tarea,gt_usuario,inscribir):
        
        while True:
            print("1- añadir tarea")
            print("2- completar tarea")
            print("3- mostrar tarea")
            print("4- eliminar tarea")
            print("5- guardar_archivo")
            print("6- salir del programa")
            try:
               opciones = int(input("ingrese una de las (1-4): "))
               if opciones < 1 or opciones > 6:
                   Mensaje.mensaje("la opcion introducida no es validad ingrese una opcion entre 1-4")
            except ValueError:
                Mensaje.mensaje(f"la opcion ingresada no es valida, ingrese un numero entre (1-4)")
                continue
            if opciones == 1:
              gc_tarea.mostrar_catalogo()
              gestor_deciciones.gestor_opciones(gc_tarea,gt_usuario,inscribir,gt_usuario.añadir_tarea_usuario)

            elif opciones == 2:
                gestor_deciciones.gestor_mostrar_tarea_usuario(inscribir,gt_usuario.mostrar_tarea)
                gestor_deciciones.gestor_opciones(gc_tarea,gt_usuario,inscribir,gt_usuario.completar_tarea)

            elif opciones == 3:
                gestor_deciciones.gestor_mostrar_tarea_usuario(inscribir,gt_usuario.mostrar_tarea)

            elif opciones == 4:
                gestor_deciciones.gestor_opciones(gc_tarea,gt_usuario,inscribir,gt_usuario.eliminar_tarea_usuario)
            
            elif opciones == 5:
                usuario_valido = gt_usuario.validar_usuario_inscrito(inscribir)
                if usuario_valido.dict_tareas:
                    tarea_valida = gt_usuario.validar_tarea_catalogo(gc_tarea)
                    archivo_guardar = input("ingrese un nombre para el archivo")
                    gt_usuario.guardar_archivo(tarea_valida,archivo_guardar)
                    Mensaje.mensaje(f"archivo '{archivo_guardar}' guardado con exito")
                
            elif opciones == 6:
                Mensaje.mensaje("gracias por participar🥰!!")
                break
            
                


class GestorDeciciones:
    
    def gestor_opciones(self,gc_tarea,gt_usuario,inscribir,accion):#pasamos los metodos a las variables
                                                                   #'usu_valido,tarea_valida para poder 
                                                                   #pasarlo como parametros a la fucion
        gc_tarea.mostrar_catalogo()                                # ACCION
        while True:
            usu_validado = gt_usuario.validar_usuario_inscrito(inscribir)
            if usu_validado == None:
                return
            tarea_validada = gt_usuario.validar_tarea_catalogo(gc_tarea)
            if tarea_validada == None:
                continue
            
            accion(tarea_validada,usu_validado)
            self.sub_menu(gc_tarea,gt_usuario,inscribir)
            


    def gestor_mostrar_tarea_usuario(self,inscribir,accion):
        nom_usuario = input("ingrese su nombre usuario: ")
        usuario  = next(( u for u in inscribir.usuarios_inscritos.values() if nom_usuario == u.nombre),None)
        if not usuario:
            Mensaje.mensaje("usuario no encontrado")
            if not usuario.dict_tareas:
                Mensaje.mensaje("en estos momentos no tiene tareas para mostrar")

        accion(usuario)

    def sub_menu(self,gc_tarea,gt_usuario,inscribir):
            
            decidir = input("desea permanecer en el menu actual o volver al menu principal ('Si'(permanecer👇)  'No' (menu principal🚀)")
            if decidir == 'si':
                self.gestor_opciones(gc_tarea,gt_usuario,inscribir,gt_usuario.añadir_tarea_usuario)
            elif decidir == 'no':
                MenuPrincipal.menu(gc_tarea,gt_usuario,inscribir)
            else:
                Mensaje.mensaje(f"la respuesta añadida no es correcta")
                self.sub_menu(gc_tarea,gt_usuario,inscribir)
            
            



mi_gestor = GestorCatalogoTareas()
mi_gestor_usuario = GestorTareasUsuario()
inscripcion = InscribirUsuario()
gestor_deciciones = GestorDeciciones()
archivo = "archivo.json"
tarea_1 = Tareas("01","ejercicio","correr")
tarea_2 = Tareas("02","trabajar","limpiar la casa")
tarea_3 = Tareas("03","lavar","poner la lavadora")
tarea_4 = Tareas("04","bailar","ir escuela de baile")
tarea_5 = Tareas("05","conducir","ir autoescuela ")
tarea_6 = Tareas("06","estudiar","programacion")


usuario_1 = Usuario("01",'sandy')
usuario_2 = Usuario("02",'yude')
usuario_3 = Usuario("03",'luis')
usuario_4 = Usuario("04",'juan')
usuario_5 = Usuario("05",'alan')
usuario_6 = Usuario("06",'carmen')

usuario_7 = Usuario("07","laia")# este usuario solo lo utilice
                                #para realizar comprobaciones

inscripcion.inscribir_usuarios(usuario_1)

mi_gestor.agregar_catalogo(tarea_1)
mi_gestor.agregar_catalogo(tarea_2)
mi_gestor.agregar_catalogo(tarea_3)
mi_gestor.agregar_catalogo(tarea_4)
mi_gestor.agregar_catalogo(tarea_5)
mi_gestor.agregar_catalogo(tarea_6)

# mi_gestor_usuario.validar_tarea_catalogo(mi_gestor,"01") (ambos solo fueron usados para realizar pruebas)
# mi_gestor_usuario.validar_usuario_inscrito(inscripcion,usuario_7)(este tambien)

menu_principal = MenuPrincipal()
menu_principal.menu(mi_gestor,mi_gestor_usuario,inscripcion)

#mi_gestor_usuario.añadir_tarea_usuario(tarea_1,usuario_1)
# mi_gestor_usuario.añadir_tarea_usuario(tarea_2,usuario_1)
# mi_gestor_usuario.añadir_tarea_usuario(tarea_3,usuario_2)
# mi_gestor_usuario.añadir_tarea_usuario(tarea_4,usuario_2)
# mi_gestor_usuario.añadir_tarea_usuario(tarea_5,usuario_3)
# mi_gestor_usuario.añadir_tarea_usuario(tarea_6,usuario_3)


# mi_gestor_usuario.completar_tarea(tarea_1,usuario_1)
# mi_gestor_usuario.completar_tarea(tarea_1,usuario_1)

# mi_gestor_usuario.mostrar_tarea(usuario_2)
# mi_gestor_usuario.eliminar_tarea_usuario(tarea_1,usuario_1)
# mi_gestor_usuario.mostrar_tarea(usuario_4)
# mi_gestor.mostrar_catalogo()# realizando pruebas del archivoq
