
def decorador(funcion):
    def envoltura(*args):
        print(f"\n**** {funcion.__name__} *****")
        funcion(*args)
        
    return  envoltura
try:
    with open("archivo_clases.txt", "r") as archivo:
        objetos_clase = archivo.read()
except FileNotFoundError:
    print("archivo no encontrado")
else:
    print("archivo de clases",objetos_clase)

class Empleado:
    def __init__(self,nombre,edad,puesto,salario):
        self.nombre = nombre
        self.edad = edad
        self.puesto = puesto
        self.salario = salario
    def mostrar_info(self):
        print(f"nombre:{self.nombre}\nedad: {self.edad}\npuesto: {self.puesto}\nsalario: {self.salario}")


    @decorador    
    def incrementar_salario(self,porciento):
        self.salario +=  porciento * self.salario / 100
        self.mostrar_info()
class Empresa:
    def __init__(self,lista_empleados = None):
        self.lista_empleado = lista_empleados if lista_empleados else []
    @decorador
    def agregar_empleado(self,empleado = []):
        self.lista_empleado.append(empleado)
        print(f"empleado {empleado.nombre} añadido a la lista")
    @decorador       
    def mostrar_todos_empleados(self):
        for nombres in self.lista_empleado:
            nombres.mostrar_info()
    @decorador        
    def aumentar_salarios(self,porciento):
        for nom_empleado in self.lista_empleado:
            nom_empleado.salario += porciento * nom_empleado.salario / 100
            nom_empleado.mostrar_info()


empleado_1 = Empleado("sandy",42,"repartidor",1300)
empleado_1.mostrar_info()
empleado_1.incrementar_salario(20)
empleado_2 = Empleado("yude",34,"cajera",1300)

lista_empleados = Empresa()
lista_empleados.agregar_empleado(empleado_1)
lista_empleados.agregar_empleado(empleado_2)
lista_empleados.mostrar_todos_empleados()
lista_empleados.aumentar_salarios(20)

