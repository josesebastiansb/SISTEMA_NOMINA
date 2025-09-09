from components import Menu
from utilities import borrarPantalla
from crud_empleado import CrudEmployees
from crud_nomina import CrudNomina


# Menú Principal
opc = ''
while opc != '3':
    borrarPantalla()
    menu_main = Menu("Menu Nómina", ["1) Empleados","2) Nóminas","3) Salir"], 20, 10)
    opc = menu_main.menu()

    if opc == "1":
        menu_emp = CrudEmployees()
        opc1 = ''
        while opc1 != '5':
            borrarPantalla()
            menu_sub = Menu("Menu Empleados", ["1) Ingresar","2) Actualizar","3) Eliminar","4) Consultar","5) Salir"], 20,10)
            opc1 = menu_sub.menu()
            if opc1 == "1":
                menu_emp.create()
            elif opc1 == "2":
                menu_emp.update()
            elif opc1 == "3":
                menu_emp.delete()
            elif opc1 == "4":
                menu_emp.consult()

    elif opc == "2":
        menu_nom = CrudNomina()
        opc2 = ''
        while opc2 != '5':
            borrarPantalla()
            menu_sub = Menu("Menu Nóminas", ["1) Generar","2) Actualizar","3) Eliminar","4) Consultar","5) Salir"], 20,10)
            opc2 = menu_sub.menu()
            if opc2 == "1":
                menu_nom.create()
            elif opc2 == "2":
                menu_nom.update()
            elif opc2 == "3":
                menu_nom.delete()
            elif opc2 == "4":
                menu_nom.consult()

borrarPantalla()
input("Presione una tecla para salir...")
borrarPantalla()
