import os

def borrarPantalla():
    os.system("cls" if os.name == "nt" else "clear")

def gotoxy(x:int, y:int):
    # Simulación sencilla (sin mover cursor en consola básica)
    # Si quieres movimiento real: usa 'curses' o códigos ANSI
    print(" " * x, end="")

# Colores ANSI
reset_color = "\033[0m"
red_color = "\033[31m"
green_color = "\033[32m"
yellow_color = "\033[33m"
blue_color = "\033[34m"
purple_color = "\033[35m"
cyan_color = "\033[36m"
