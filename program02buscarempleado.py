import requests
print("Buscar Empleado Api")
url = "https://apiejemplos2026a.azurewebsites.net/"
idempleado = input("Id Empleado a buscar: ")
peticion = f"api/empleados/{idempleado}"
response = requests.get(F"{url}{peticion}")
empleado = response.json()
print(f"{empleado['apellido']} {empleado['oficio']}")
print("fin del programa")
