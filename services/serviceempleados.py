import requests


class ServiceEmpleados:
    def loginEmpleado(self):
       self.url = "https://apiejemplos2026a.azurewebsites.net/" 

       self
    def loginEmpleados(self, idempleado, apellido):
        peticion = "api/authEmpleados/login"
        info = {
            "userName": apellido,
            "password": idempleado

            
        }
        response = requests.post(f"{self.url} {peticion}", json=info)
        data = response.json()
        token = data["response"]

        return token

    def getPerfilEmpleado(self, token, authorization):
        peticion = "api/EmpleadosAuth/PerfilAuth"
        #Como tiene autorizacion tenemos que pasar
        #el token en el header
        headers = {authorization: "Bearer " + token}
        response = requests.get(f"{self.url}{peticion}", headers=headers)
        data = response.json
        emp = Empleado() # type: ignore
        emp.apellido = data["idEmpleado"]
        emp.oficio = data["oficio"]
        emp.departamento = data["departamento"]
        
        return emp


     
