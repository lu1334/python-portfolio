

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
        self.lista_usuario = []
    def __str__(self):
        return f"id: {self.id_usuario}\nombre: {self.nombre}"
    
    def describir_estado(self):
        return "completada" if self.estado else "pendiente"

    
class GestorTareasUsuario:
    def __init__(self):
        self.tareas_usuario = {}

    @decorador
    def añadir_tarea(self,catalogo,tarea,usuario):
        if tarea in catalogo.catalogo_tareas:
            self.tareas_usuario[tarea.id_tarea] = {'nombre': tarea.nom_tarea,'descripcion': tarea.descripcion,'estado':usuario.describir_estado()}
            print(f"tarea {tarea.nom_tarea} añadida a la agenda ususario")
            usuario.lista_usuario.append(self.tareas_usuario)#agregamos el dict a la lista del usuario
        else:
            print(f"la tarea {tarea.nom_tarea} no ha sido encontrada")

    @decorador
    def completar_tarea(self,tarea,usuario):
        if tarea.id_tarea in self.tareas_usuario:
            if self.tareas_usuario in usuario.lista_usuario:
                usuario.estado = True
                self.tareas_usuario[tarea.id_tarea]['estado'] = usuario.describir_estado()
                print("tareas completada con exito")
    @decorador
    def mostrar_tareas_usuario(self,usuario):
        if self.tareas_usuario in usuario.lista_usuario:
            for ident,items in self.tareas_usuario.items():
                print(f"id: {ident}")
                print(f"tarea: {items['nombre']}\ndescripcion: {items['descripcion']}\nestado: {items['estado']}")
        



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
    

    
class GestorCatalogoTareas:#solo se encargara de gestiornar el catalogo
    def __init__(self):
        self.catalogo_tareas = []

    @decorador
    def agregar_catalogo(self,tarea):# este metodo su inica funcion es agregar tareas al catologo
                                     #las cuales serviran luego como menu para que el usuario pueda intereactuar con ellas
        if tarea not in self.catalogo_tareas:
            self.catalogo_tareas.append(tarea)
            print(f"tarea {tarea.nom_tarea} añadida al catalogo")
        else:
            print(f"la tarea {tarea.nom_tarea} ya se encuentra en el catalogo")
        

    @decorador
    def eliminar_tarea(self,tarea):# este metodo solo se encargara de eliminar las teras del catologo
                                   #esta pensado para ser usado solo por el desarrollador no por el usuario
        if tarea in self.catalogo_tareas:
            self.catalogo_tareas.remove(tarea)
            print(f"tarea {tarea.nom_tarea} eliminada ")
        
    @decorador
    def mostrar_catalogo(self):# muestras las tareas que han sido añadidas al catalogo 
        if self.catalogo_tareas:
            for tarea in self.catalogo_tareas:
                print(tarea)
                print("_"*30)
        else:
            print("en estos momentos el catalogo no tiene tareas para mostrar")

mi_gestor = GestorCatalogoTareas()
tarea_1 = Tareas("01","ejercicio","correr")
tarea_2 = Tareas("02","trabajar","limpiar la casa")
tarea_3 = Tareas("03","conducir","mi coche")
usuario_1 = Usuario("01",'sandy')
mi_gestor_usuario = GestorTareasUsuario()

mi_gestor.agregar_catalogo(tarea_1)
mi_gestor.agregar_catalogo(tarea_1)
mi_gestor.agregar_catalogo(tarea_2)
mi_gestor.agregar_catalogo(tarea_2)


mi_gestor_usuario.añadir_tarea(mi_gestor,tarea_2,usuario_1)
mi_gestor_usuario.completar_tarea(tarea_2,usuario_1)
mi_gestor_usuario.mostrar_tareas_usuario(usuario_1)
mi_gestor.mostrar_catalogo()

