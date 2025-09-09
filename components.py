class Menu:
    def __init__(self, titulo: str, opciones: list, x: int, y: int):
        self.titulo = titulo
        self.opciones = opciones
        self.x = x
        self.y = y

    def menu(self) -> str:
        print("\033c", end="")  # limpia pantalla
        print("="*60)
        print(f"{self.titulo:^60}")
        print("="*60)
        for opcion in self.opciones:
            print(opcion)
        print("="*60)
        return input("Seleccione opción: ")

class Valida:
    def solo_numeros(self, mensaje_error: str, x:int=0, y:int=0) -> str:
        while True:
            dato = input()
            if dato.isdigit():
                return dato
            else:
                print(mensaje_error)
