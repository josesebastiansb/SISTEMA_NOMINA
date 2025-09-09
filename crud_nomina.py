# crud_nomina.py
from clsJson import JsonFile
from utilities import borrarPantalla, gotoxy, green_color, red_color, yellow_color, reset_color, blue_color
from components import Valida
from iCrud import ICrud
from models import Empleado, DetalleNomina, Nomina
from functools import reduce
import time

class CrudNomina(ICrud):
    def __init__(self):
        self.file_nomina = JsonFile("archivos/nominas.json")
        self.file_empleados = JsonFile("archivos/empleados.json")
        self.valida = Valida()

    # Generar nómina mensual
    def create(self):
         borrarPantalla()
         gotoxy(2,1); print(green_color+"*"*90+reset_color)
         gotoxy(30,2); print(blue_color+"Generación de Nómina Mensual"+reset_color)
         aniomes = input("Ingrese año y mes (YYYY-MM): ")
 
         empleados_data = self.file_empleados.read()
         if not empleados_data:
            print(red_color + "No hay empleados registrados." + reset_color)
            input("\nPresione una tecla para continuar...")
            return
        
         nomina = Nomina(id=len(self.file_nomina.read())+1, aniomes=aniomes)

         line = 1
         gotoxy(2,3); print("Id  Empleado         Sueldo   Bono  Tot.Ing  IESS  Prestamo  Tot.Des  Neto")
         for emp_data in empleados_data:
            empleado = Empleado(emp_data["cedula"], emp_data["nombre"], emp_data["sueldo"], emp_data["departamento"], emp_data["cargo"])
            detalle = DetalleNomina(line, empleado, Nomina.BONO, Nomina.PRESTAMO)
            nomina.agregar_detalle(detalle)
            gotoxy(2,3+line); 
            print(f"{line:<3} {empleado.nombre:<15} {detalle.sueldo:<7} {detalle.bono:<5} {detalle.tot_ing:<8} {detalle.iess:<5} {detalle.prestamo:<8} {detalle.tot_des:<7} {detalle.neto:<7}")
            line += 1

        # Guardar en JSON
         data_to_save = {
            "id": nomina.id,
            "aniomes": nomina.aniomes,
            "tot_ing": nomina.tot_ing,
            "tot_des": nomina.tot_des,
            "neto": nomina.neto,
            "detalles": [
                {
                    "id": d.id,
                    "empleado": d.empleado.nombre,
                    "sueldo": d.sueldo,
                    "bono": d.bono,
                    "tot_ing": d.tot_ing,
                    "iess": d.iess,
                    "prestamo": d.prestamo,
                    "tot_des": d.tot_des,
                    "neto": d.neto
                } for d in nomina.detalles
            ]
        }

         nominas_json = self.file_nomina.read()
         nominas_json.append(data_to_save)
         self.file_nomina.save(nominas_json)

         gotoxy(20, 6); print(green_color+"Nómina generada ✔"+reset_color)
         input("\nPresione una tecla para continuar...")

       # Consultar nómina
    def consult(self):
        borrarPantalla()
        print("=== Consulta de Nómina ===")
        aniomes = input("Ingrese mes a consultar (YYYY-MM o Enter para todas): ")
        nominas_data = self.file_nomina.read()
        if aniomes:
            nominas_data = list(filter(lambda n: n["aniomes"] == aniomes, nominas_data))

        if not nominas_data:
            print(yellow_color + "No hay nóminas para mostrar." + reset_color)
            input("\nPresione una tecla para continuar...")
            return

        for nomina in nominas_data:
            print(f"\nNómina ID: {nomina['id']}   Mes: {nomina['aniomes']}")
            print("="*70)
            print(f"{'ID':<5} {'Empleado':<20} {'Sueldo':>10} {'Neto':>10}")
            print("-"*70)
            for d in nomina["detalles"]:
                print(f"{d['id']:<5} {d['empleado']:<20} {d['sueldo']:>10.2f} {d['neto']:>10.2f}")
            print("="*70)

            # Estadísticas
            netos = [d["neto"] for d in nomina["detalles"]]
            sueldos = [d["sueldo"] for d in nomina["detalles"]]
            mayor_neto = max(nomina["detalles"], key=lambda x: x["neto"])
            menor_neto = min(nomina["detalles"], key=lambda x: x["neto"])
            alto_sueldo = [e for e in nomina["detalles"] if e["sueldo"] > 1000]
            promedio_sueldo = round(sum(sueldos) / len(sueldos), 2)

            print(f"{'Total Neto Pagado:':<25}{reduce(lambda a,b: a+b, netos):>10.2f}")
            print(f"{'Empleado con mayor neto:':<25}{mayor_neto['empleado']} ({mayor_neto['neto']})")
            print(f"{'Empleado con menor neto:':<25}{menor_neto['empleado']} ({menor_neto['neto']})")
            print(f"{'Empleados sueldo > 1000:':<25}{[e['empleado'] for e in alto_sueldo]}")
            print(f"{'Promedio de sueldos:':<25}{promedio_sueldo:>10.2f}")
            print("="*70)

        input("\nPresione una tecla para continuar...")


    # No aplica update/deletes porque nómina mensual se genera completa
        # Actualizar nómina
    def update(self):
        borrarPantalla()
        print("=== Actualizar Nómina ===")
        aniomes = input("Ingrese mes de nómina a actualizar (YYYY-MM): ")
        nominas_data = self.file_nomina.read()

        for nom in nominas_data:
            if nom["aniomes"] == aniomes:
                print(f"Nómina encontrada (ID {nom['id']}), Total Neto actual: {nom['neto']}")
                nuevo_total = input("Nuevo total neto (Enter para no modificar): ")
                if nuevo_total.strip():
                    try:
                        nom["neto"] = float(nuevo_total)
                        self.file_nomina.save(nominas_data)
                        print(green_color + "Nómina actualizada con éxito." + reset_color)
                    except ValueError:
                        print(red_color + "Error: debe ingresar un número válido." + reset_color)
                else:
                    print(yellow_color + "No se modificó el total neto." + reset_color)
                break
        else:
            print(red_color + "No se encontró la nómina." + reset_color)

        input("\nPresione una tecla para continuar...")
 # Eliminar nómina
    def delete(self):
        borrarPantalla()
        print("=== Eliminar Nómina ===")
        aniomes = input("Ingrese mes de nómina a eliminar (YYYY-MM): ")
        nominas_data = self.file_nomina.read()

        nueva_lista = [n for n in nominas_data if n["aniomes"] != aniomes]

        if len(nueva_lista) < len(nominas_data):
            self.file_nomina.save(nueva_lista)
            print(green_color + "Nómina eliminada con éxito." + reset_color)
        else:
            print(red_color + "No se encontró ninguna nómina con ese período." + reset_color)

        input("\nPresione una tecla para continuar...")