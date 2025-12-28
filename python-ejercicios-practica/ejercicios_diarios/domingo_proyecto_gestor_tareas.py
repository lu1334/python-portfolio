def decorador(funcion):
    def envoltura(*args,**kwargs):
        print(f"FUNCION____'{funcion.__name__}'_______ EJECUTADA")
        resultado = funcion(*args,**kwargs)
        print(f"_____FINALIZADA________")
        return resultado
    return envoltura

        
class Tarea:
    def __init__(self,nombre,prioridad,completada = False):
        self.nombre = nombre
        self.prioridad = prioridad
        self.completada = completada
    @decorador
    def marcar_completada(self):
        self.completada = True
        print(f"tarea  '{self.nombre}' marcada como completada")
        

    def __str__(self):
        estado = "completado" if self.completada else "pendiente"
        return f"\nnombre: {self.nombre}\nprioridad: {self.prioridad}\nestado: {estado}\n"

        


class GestorDeTareas:
    def __init__(self):
        self.tareas = []
        
    @decorador
    def agregar_tareas(self,tarea):
        if tarea not in self.tareas:
            self.tareas.append(tarea)
            print(f"tarea {tarea.nombre} añadida\n")
        else:
            print(f"la tarea {tarea.nombre} ya esta en el sistema\n")

    @decorador
    def lista_tareas(self):
        print("------TAREAS------")
        if self.tareas:
            for tarea in self.tareas:
                print(tarea)
        else:
            print("no hay tareas para mostrar, agregue una tarea")
    @decorador
    def eliminar_tareas(self,indice_eliminar):
        if indice_eliminar < 1 or indice_eliminar > len(self.tareas):
            print(f"indice {indice_eliminar} no valido")
            return
        for indice,tarea in enumerate(self.tareas,start= 1):
            if indice_eliminar == indice:
                self.tareas.remove(tarea)
                print(f"tarea '{tarea.nombre}' eliminada")
    @decorador        
    def filtrar_completadas(self):
        for tarea in self.tareas:
            if tarea.completada:
                print(tarea) 
    @decorador
    def filtrar_pendientes(self):
        for tarea in self.tareas:
            if not tarea.completada:
                print(tarea)

class InterfazUsuario:
    def __init__(self):
        self.gestordetareas = GestorDeTareas()

    def menu_usuario(self):
        while True:
            print("\n___menu de tareas____\n")
            print("1- crear tarea")
            print("2- editar tarea")
            print("3- marcar tarea como completada")
            print("4- filtrar tareas pendientes")
            print("5- filtrar tareas completadas")
            print("6- eliminar tarea")
            print("7- mostrar la lista de tareas\n")
            print("8- salir del programa")
            
            try:
                self.opciones = int(input("ingrese una de las opciones del menu (1 -7):"))
                if self.opciones < 1 or self.opciones > 7:
                    print("opcion no valida, por favor ingrese un numero del 1-7")
                    continue
            except ValueError:
                print("opcion no valida por favor ingrese un numero")
                continue
            if self.opciones == 1:
                nombre_tarea = input("ingrese un nombre para su tarea (solo letras sin signos o numeros) : ")
                try:
                 prioridad = int(input("ingrese la prioridad (solo numero 1 -3)\n :"))
                except ValueError:
                    print("ingrese un numero (1-3)")
                    continue
                tarea_1 = Tarea(nombre_tarea,prioridad,False)
                self.gestordetareas.agregar_tareas(tarea_1)
                print(f"tarea '{tarea_1.nombre}' creada y añadida con exito")

            elif self.opciones == 2:
                try:
                    indice = int(input("ingrese el indice de la tarea que desea editar :"))
                except(ValueError,IndexError):
                    print("indice invalido vuelva a intentarlo")
                nuevo_nombre = input(" ingrese un nuevo nombre")
                try:
                    nueva_prioridad = int(input("ingrese la nueva prioridad :"))
                except ValueError:
                    print("el numero de prioridad no es valido ingrese un numero del 1-3")
                    continue
                self.gestordetareas.tareas[indice -1] = Tarea(nuevo_nombre,nueva_prioridad,False)
               

            elif self.opciones == 3:
                try:
                    indice = int(input("ingrese el indice de la tarea que desea completar :"))
                    self.gestordetareas.tareas[indice -1].marcar_completada()
                    print(f"tarea completada")
                except (ValueError,IndexError):
                    print("indice no valido")
                    continue
            elif self.opciones == 4:
                self.gestordetareas.filtrar_completadas()

            elif self.opciones == 5:
                self.gestordetareas.filtrar_pendientes()

            elif self.opciones == 6:
                self.gestordetareas.lista_tareas()
                try:
                    indice = int(input("ingrese la tarea que desea eliminar"))
                    self.gestordetareas.eliminar_tareas(indice)
                except(ValueError,IndexError):
                    print("indice no valido, vuelva a intentarlo")
                    continue
            elif self.opciones == 7:
                self.gestordetareas.lista_tareas()

            elif self.opciones == 8:
                print("fin del pragrama")
                break
               


                
                    


            
inter_faz = InterfazUsuario()
inter_faz.menu_usuario()
