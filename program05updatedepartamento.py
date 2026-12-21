import requests
print("PUT Api Departamentos")
url = "https://apiejemplos2026a.azurewebsites.net/"
iddepartamento = int(input("Id Departamento a modificar:"))
nombre = input("Nombre Departamento:")
localidad = input("Localidad")
departamento = {
    "idDepartamento": iddepartamento,
    "nombre": nombre,
    "localidad": localidad
}
peticion = f"api/departamentos"
response = requests.put(f"{url}{peticion}", json=departamento)
print(f"respuesta de la peticion: ", {response.status_code})
print("Fin del programa")



