# crud_empleado.py
from clsJson import JsonFile
from utilities import borrarPantalla, gotoxy, green_color, red_color, yellow_color, reset_color
from components import Valida
from iCrud import ICrud

class CrudEmpleado(ICrud):
    def __init__(self):
        self.file = JsonFile("archivos/empleados.json")
        self.valida = Valida()
def create(self):
    borrarPantalla()
    print("=== Registro de Empleado ===")
    
    # Pedir cédula
    cedula = self.valida.solo_numeros("Cédula inválida")
    
    data = self.file.read()
    
    # Validar duplicado
    for emp in data:
        if emp["cedula"] == cedula:
            print(red_color + f"Error: la cédula {cedula} ya está registrada." + reset_color)
            return  # salir sin registrar
    
    # Pedir los demás datos
    nombre = input("Nombre: ")
    cargo = input("Cargo: ")
    salario = float(input("Salario base: "))

    # Guardar
    data.append({
        "cedula": cedula,
        "nombre": nombre,
        "cargo": cargo,
        "salario": salario
    })
    self.file.save(data)
    print(green_color + "Empleado registrado con éxito." + reset_color)
    
    def update(self):
        borrarPantalla()
        print("=== Modificar Empleado ===")
        codigo = self.valida.solo_numeros("Código inválido")
        data = self.file.read()
        for emp in data:
            if emp["codigo"] == codigo:
                print("Empleado encontrado:", emp)
                emp["nombre"] = input("Nuevo nombre: ") or emp["nombre"]
                emp["cargo"] = input("Nuevo cargo: ") or emp["cargo"]
                nuevo_salario = input("Nuevo salario: ")
                if nuevo_salario:
                    emp["salario"] = float(nuevo_salario)
                self.file.save(data)
                print(green_color + "Empleado modificado con éxito." + reset_color)
                return
        print(red_color + "Empleado no encontrado." + reset_color)

    def delete(self):
        borrarPantalla()
        print("=== Eliminar Empleado ===")
        codigo = self.valida.solo_numeros("Código inválido")
        data = self.file.read()
        new_data = [emp for emp in data if emp["codigo"] != codigo]
        if len(new_data) < len(data):
            self.file.save(new_data)
            print(green_color + "Empleado eliminado." + reset_color)
        else:
            print(red_color + "Empleado no encontrado." + reset_color)

    def consult(self):
        borrarPantalla()
        print("=== Consulta de Empleados ===")
        data = self.file.read()
        if not data:
            print(yellow_color + "No hay empleados registrados." + reset_color)
            return
        for emp in data:
            print(f"Código: {emp['codigo']}, Nombre: {emp['nombre']}, Cargo: {emp['cargo']}, Salario: {emp['salario']}")


from utilities import borrarPantalla, gotoxy, reset_color, red_color, green_color, yellow_color, blue_color
from clsJson import JsonFile
from iCrud import ICrud
import time, os

path, _ = os.path.split(os.path.abspath(__file__))

class CrudEmployees(ICrud):
    def create(self):
        borrarPantalla()
        gotoxy(2,1); print(green_color+"*"*90+reset_color)
        gotoxy(30,2); print(blue_color+"Registro de Empleado"+reset_color)
        nombre = input("Nombre: ")
        cedula = input("Cédula: ")

        # Validar cédula duplicada
        json_file = JsonFile(path+'/archivos/empleados.json')
        empleados = json_file.read()
        for emp in empleados:
            if emp["cedula"] == cedula:
                print(red_color+f"La cédula {cedula} ya está registrada ❌"+reset_color)
                time.sleep(2)
                return

        departamento = input("Departamento: ")
        cargo = input("Cargo: ")
        salario = float(input("Salario: "))

        empleados.append({
            "cedula": cedula,
            "nombre": nombre,
            "departamento": departamento,
            "cargo": cargo,
            "sueldo": salario
        })
        json_file.save(empleados)
        print(green_color+"Empleado registrado ✔"+reset_color)
        time.sleep(2)

    def update(self):
        borrarPantalla()
        gotoxy(2,1); print(green_color+"*"*90+reset_color)
        gotoxy(30,2); print(blue_color+"Actualizar Empleado"+reset_color)
        cedula = input("Ingrese la cédula del empleado: ")
        json_file = JsonFile(path+'/archivos/empleados.json')
        empleados = json_file.read()
        for emp in empleados:
            if emp["cedula"] == cedula:
                print(f"Empleado encontrado: {emp['nombre']} - {emp['departamento']} - {emp['cargo']} - {emp['sueldo']}")
                emp["nombre"] = input("Nuevo nombre: ") or emp["nombre"]
                emp["departamento"] = input("Nuevo departamento: ") or emp["departamento"]
                emp["cargo"] = input("Nuevo cargo: ") or emp["cargo"]
                salario = input("Nuevo salario: ")
                emp["sueldo"] = float(salario) if salario else emp["sueldo"]
                json_file.save(empleados)
                print(green_color+"Empleado actualizado ✔"+reset_color)
                time.sleep(2)
                return
        print(red_color+"Empleado no encontrado ❌"+reset_color)
        time.sleep(2)


    def delete(self):
            borrarPantalla()
            gotoxy(2,1); print(green_color+"*"*90+reset_color)
            gotoxy(30,2); print(red_color+"Eliminar Empleado"+reset_color)
            cedula = input("Ingrese la cédula del empleado a eliminar: ")
            json_file = JsonFile(path+'/archivos/empleados.json')
            empleados = json_file.read()
            nuevos = [emp for emp in empleados if emp["cedula"] != cedula]
            if len(nuevos) < len(empleados):
                json_file.save(nuevos)
                print(green_color+"Empleado eliminado ✔"+reset_color)
            else:
                print(red_color+"Empleado no encontrado ❌"+reset_color)
            time.sleep(2)
            
            
    def consult(self):
        borrarPantalla()
        print(green_color + "*"*90 + reset_color)
        print(blue_color + "Consulta de Empleados".center(90) + reset_color)
        print("-"*90)

        json_file = JsonFile(path+'/archivos/empleados.json')
        empleados = json_file.read()

        if not empleados:
            print(yellow_color + "No hay empleados registrados.".center(90) + reset_color)
        else:
            # Encabezados de la tabla
            print(f"{'Cédula':<12} {'Nombre':<20} {'Departamento':<15} {'Cargo':<15} {'Salario':<10}")
            print("-"*75)
            # Datos
            for emp in empleados:
                print(f"{emp['cedula']:<12} {emp['nombre']:<20} {emp['departamento']:<15} {emp['cargo']:<15} {emp['sueldo']:<10}")
            print("-"*75)

        input("Presione una tecla para continuar...")  # La pantalla se mantiene hasta que el usuario presione algo
