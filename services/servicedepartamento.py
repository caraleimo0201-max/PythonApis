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

    
    def buscarDepartamento(self, iddept):
        peticion = "api/departamentos/{iddept}"
        response = requests.get(F"{self.url}{peticion}")
        #extraemos los datos json
        data = response.json()
        #Creamos el departamento para devolver a program
        departamento = Departamento()
        departamento.numero = data["idDepartamento"]
        departamento.nombre = data["nombre"]
        departamento.localidad = data["localidad"]
        return departamento

    def insertarDepartamentos(self, id, nombre, localidad):
        peticion = "api/departamentos"
        dept = {
            "idDepartamentos": id,
            "nombre": nombre,
            "localidad": localidad
        }
        response = requests.post(F"{self.url}{peticion}", json=dept)
        return response.status_code


    def eliminarDepartamento(self, id):
        peticion = "api/departamentos/{id}"
        response = requests.delete(F"{self.url}{peticion}")
        return response.status_code

    def updateDepartamentos(self, id, nombre, localidad):
        peticion = "api/departamento"
        dept = {
            "idDepartamento": id,
            "nombre": nombre,
            "localidad": localidad

        }
        response = requests.put(F"{self.url}{peticion}")
        return response.status_code


    



    