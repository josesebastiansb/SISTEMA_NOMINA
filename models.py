# models.py

from typing import List

class Empleado:
    def __init__(self, cedula: str, nombre: str, sueldo: float, departamento: str, cargo: str):
        self.cedula = cedula
        self.nombre = nombre
        self.sueldo = sueldo
        self.departamento = departamento
        self.cargo = cargo

    def to_dict(self):
        return {
            "cedula": self.cedula,
            "nombre": self.nombre,
            "sueldo": self.sueldo,
            "departamento": self.departamento,
            "cargo": self.cargo
        }

class DetalleNomina:
    def __init__(self, id: int, empleado: Empleado, bono: float, prestamo: float):
        self.id = id
        self.empleado = empleado
        self.sueldo = empleado.sueldo
        self.bono = bono
        self.tot_ing = self.sueldo + self.bono
        self.iess = round(self.sueldo * 0.0945, 2)
        self.prestamo = prestamo
        self.tot_des = self.iess + self.prestamo
        self.neto = self.tot_ing - self.tot_des

class Nomina:
    BONO = 50.0
    PRESTAMO = 20.0

    def __init__(self, id: int, aniomes: str):
        self.id = id
        self.aniomes = aniomes
        self.tot_ing = 0.0
        self.tot_des = 0.0
        self.neto = 0.0
        self.detalles: List[DetalleNomina] = []

    def agregar_detalle(self, detalle: DetalleNomina):
        self.detalles.append(detalle)
        self.tot_ing += detalle.tot_ing
        self.tot_des += detalle.tot_des
        self.neto += detalle.neto
