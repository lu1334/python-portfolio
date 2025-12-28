import json
nom_arch = "inventario.json"
with open(nom_arch,'r') as file:
    datos = json.load(file)
    print(datos)
datos['nombre'] = {'edad':42,
                   'sexo': 'femenino',
                   'pais':'cuba'
                   }

with open(nom_arch,'w') as file:
    json.dump(datos,file,indent=4)
