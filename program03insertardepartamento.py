import requests
print("POST Api Departamentos")
url = "https://apiejemplos2026a.azurewebsites.net/"
peticion = "api/departamentos"
#Debemos tener en cuenta el tipo de dato
idDepartamento = int(input("Id Departamento:"))
nombre = input("Nombre Departamento:")
localidad = input("Localidad:")
#Creamos un diccionario con los datos dentro de python
departamento = {
    "idDepartamento": idDepartamento,
    "nombre": nombre,
    "localidad": localidad
}
#Realizamos la peticion POST al servicio (requests)
response = requests.post(f"{url}{peticion}", json=departamento)
#Todo depende del servicio, algunos devuelve algun valor (json)
#y otro no devuelve nada.
#Para saber si esta bien o mal, pintamos el código de la respuesta
#Si es 200/204 es que todo ha ido bien
print("respuesta de la peticion: ", response.status_code)
print("Fin del programa")

