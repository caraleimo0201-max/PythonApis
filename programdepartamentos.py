from services.servicedepartamento import ServiceDepartamentos
print("Api Service Departamentos")
service = ServiceDepartamentos()
print("1.- Todos los departamentos")
print("2.- Seleccione una opcion")
opcion = int(input())
if opcion == 1:
   departamentos = service.getDepartamentos()
   for dept in departamentos: # type: ignore
       print(F"{dept.numero} {dept.nombre} {dept.localidad}")
print("Fin del programa")