import requests
from getpass import getpass

url = "https://apiejemplos2026a.azurewebsites.net/"

token = getpass("Introduzca el token: ")

headers = {
    "Authorization": "Bearer " + token
}

print("PROGRAMA EMPLEADOS AUTH")
print("1.- Perfil del empleado")
print("2.- Mostrar compañeros")

opcion = int(input("Seleccione una opción: "))

if opcion == 1:
    peticion = "api/EmpleadosAuth/PerfilAuth"

elif opcion == 2:
    peticion = "api/EmpleadosAuth/CompisAuth"

else:
    print("Opción incorrecta")
    exit()

response = requests.get(url + peticion, headers=headers)

if response.status_code == 200:
    datos = response.json()
    print(datos)
else:
    print("Error:", response.status_code)