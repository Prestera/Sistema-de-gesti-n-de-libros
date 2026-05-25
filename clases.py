class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.estado_disponible = True
        self.prestado_a = None
        
    
    
class Miembro:
    def __init__(self, nombre, dni):
       self.nombre = nombre
       self.dni = dni
       self.libros_prestados = []


class Biblioteca:           
    def __init__(self):
        self.miembros = []
        self.libros = []
    
    def agregar_miembro(self, nombre, dni):
        miembro = Miembro(nombre, dni)
        self.miembros.append(miembro)
        print("miembro agregado correctamente.")
        
    def agregar_libro(self, titulo, autor, isbn):
        nuevo_libro = Libro(titulo, autor, isbn)
        self.libros.append(nuevo_libro)
        print("Libro agregado correctamente")
                
    def prestar_libro(self, dni, isbn):

     if len(self.libros) == 0:
         print("No hay libros registrados.")     
     else:
         if len(self.miembros) == 0:
             print("No hay miembros registrados.")
         else:
             for l in self.libros:
                 if l.isbn == isbn:
                     if l.estado_disponible:
                         for m in self.miembros:
                             if m.dni == dni:
                                 m.libros_prestados.append(l)
                                 l.prestado_a = m
                                 l.estado_disponible = False
                                 print("Libro prestado correctamente.")
                                 return
                         else:
                             print("DNI inexistente.")
                             return
                     else:
                         print("Libro no disponible.")
                         return
             else:
                 print("Libro inexistente.")
                       
    def devolver_libro(self, isbn):
        for l in self.libros:
            if l.isbn == isbn:
                if l.estado_disponible == False:
                    m = l.prestado_a
                    m.libros_prestados.remove(l)
                    l.prestado_a = None
                    l.estado_disponible = True
                    print("Libro devuelto exitosamente.")     
                    return
                else:
                    print("El libro no está prestado")
                    return
        
        print("Libro inexistente.")
                               
            
    def estado_libro(self):
        for l in self.libros:
                if l.estado_disponible:
                    print(f"El libro, {l.titulo} está disponible")
                else:
                    print(f"El libro, {l.titulo} no está disponible, lo tiene {l.prestado_a.nombre}")    
            
    def estado_miembro(self):
        for m in self.miembros:
            print(f"Nombre: {m.nombre}, Dni: {m.dni}")
            
            if m.libros_prestados:
                for l in m.libros_prestados:
                    print(f"Tiene Título: {l.titulo}")
            else:
                print("No tiene libros")