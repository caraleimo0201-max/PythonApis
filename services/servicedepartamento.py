import requests
from models.departamento import Departamento
class ServiceDepartamentos:
    def __init__(self):
        self.url = "https://apiejemplos2026a.azurewebsites.net/"
    def getDepartamentos(self):
        peticion = "api/departamentos"
        response = requests.get(F"{self.url}{peticion}")
        #extraemos los datos json
        data = response.json()
        #Debemos de convertir los datos json a modelos
        lista = []
        for elem in data:
            #Creamo un modelo departamento
            departamento = Departamento()
            #Asignamos las propiedades al departamento
            departamento.numero = elem["idDepartamento"]
            departamento.nombre = elem["nombre"]
            departamento.localidad = elem["localidad"]
            #añadimos cada departamento a la lista
            lista.append(departamento)
        return lista
    