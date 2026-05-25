from clases import Biblioteca
from funciones import pedir_dni, pedir_opcion
    
def menu():
    biblio = Biblioteca()
    
    while True:
        print("""\n --- Menú ---
              1) Agregar miembro
              2) Agregar libro
              3) Prestar libro
              4) devolver libro
              5) Estado de libro
              6) estado de miembro
              7) Salir
              """)
        
        opcion = pedir_opcion()
        
        try:        
            if opcion == 1:
                nombre = input("Ingresa el nombre: ")
                dni = pedir_dni()
                biblio.agregar_miembro(nombre, dni)
        
            elif opcion == 2:
                titulo = input("Ingresa el título del libro: ")
                autor =input("Ingresa el autor: ") 
                isbn =input("Ingresa el isbn: ")
            
                biblio.agregar_libro(titulo, autor, isbn)
            
            elif opcion == 3:
                dni = pedir_dni()
                isbn = input("Ingresa el isbn: ")
                biblio.prestar_libro(dni, isbn)

            elif opcion == 4:
                isbn = input("Ingresa el isbn: ")
            
                biblio.devolver_libro(isbn)
        
            elif opcion == 5:
                biblio.estado_libro()
            
            elif opcion == 6:
                biblio.estado_miembro()
            
            elif opcion == 7:
                print("Saliendo...")
                break
            
        except Exception as e:
            print(f"Error inesperado: {e}")                
        
            
menu()    
            
            
            
            
            