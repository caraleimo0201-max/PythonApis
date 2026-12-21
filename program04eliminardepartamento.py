import requests
print("DELETE Api Departamentos")
url = "https://apiejemplos2026a.azurewebsites.net/"
iddepartamento = (input("Id Departamento a eliminar:"))
#Creamos un diccionario
peticion = f"api/departamentos/{iddepartamento}"
response = requests.delete(f"{url}{peticion}")
print("respuesta de la peticion: ", response.status_code)
print("Fin del programa")


