def pedir_dni():

    while True:
        try:
            dni = int(input("Ingrese DNI: "))
            if dni > 0:
                return dni
            else:
                print("El DNI debe ser positivo.")
        except ValueError:
            print("Error: Debe ingresar solo números.")

def pedir_opcion():

    while True:
        try:
            opcion = int(input("Elegí una opción: "))
            if 1 <= opcion <= 7:
                return opcion
            else:
                print("Opción fuera de rango.")
        except ValueError:
            print("Error: ingresá un número válido.")
            
            




