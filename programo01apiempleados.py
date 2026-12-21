import requests
import json
print("servicio Api Empleados")
#Necesitamos la url de nuestro servicio
url = "https://apiejemplos2026a.azurewebsites.net/"
#Necesitamos una peticion a un enpoint
peticion = "api/empleados"
#Mediante la libreria requests llamamos al mètodo que deseemos (GET)
# y nos devuelve la respuesta con los datos
response = requests.get(F"{url}{peticion}")
#Debemos de convertir la petición a JSON  (Diccionario Python)
#Para recuperar los datos.
#transformamos los datos a json
empleados = response.json()
print(empleados)
#Recorremos (el diccionario)para mostrar los datos de cada  empleado 
for empleado in empleados:
    #Para recuperar un dato, usamos la llave del diccionario[value]
    print(f"{empleado['idEmpleado']} {empleado['apellido']} {empleado['oficio']}")
#Mostramos un mensaje de final
print("fin del programa")
