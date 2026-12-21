from services.servicedepartamento import ServiceDepartamentos
print("Api Service Departamentos")
service = ServiceDepartamentos()
print("1.- Todos los departamentos")
print("2.- Buscar departamento")
print("3.- Insertar departamento")
print("4.- Eliminar departamento")
print("5.- Modificar depatamentos")
print(" Seleccione una opcion")
opcion = int(input())
if opcion == 1:
   departamentos = service.getDepartamentos()
   for dept in departamentos: # type: ignore
       print(F"{dept.numero} {dept.nombre} {dept.localidad}")
       
elif opcion == 2:
    iddept = int(input(" Id del departamento a buscar: "))
    dept = service.buscarDepartamento(iddept)
    print(F"{dept.numero} {dept.nombre} {dept.localidad}")

elif opcion == 3:
    id = int(input("Id del departamento: "))
    nombre = input("Nombre del departamento: ")
    localidad = input("Localidad del departamento: ")
    respuesta = service.insertarDepartamentos(id, nombre, localidad)
    print(F"Respuesta Api  {respuesta}")

elif opcion == 4:
    id = int(input("Id del departamento a eliminar: "))
    respuesta = service.eliminarDepartamento(id)
    print(F"Respuesta Api  {respuesta}")

elif opcion == 5:
    id = int(input("Id del departamento: "))
    nombre = input("Nombre del departamento: ")
    localidad = input("Localidad del departamento: ")
    respuesta = service.updateDepartamentos(id, nombre, localidad)
    print(F"Respuesta Api {respuesta}")






print("Fin del programa")