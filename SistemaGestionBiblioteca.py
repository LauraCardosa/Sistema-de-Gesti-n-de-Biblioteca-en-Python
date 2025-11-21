# Clase que representa libro con título, autor, ISBN y disponibilidad y sus respectivos Get y Set.

class Libro:
    def __init__(self, titulo, autor, isbn, disponible = True):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible

#Métodos para acceder a los atributos del libro

    def GetTitulo (self):
        return self.titulo

    def GetAutor (self):
        return self.autor

    def GetISBN (self):
        return self.isbn

    def GetDisponible (self):
        return self.disponible
    
    # Métodos para acceder a los atributos del libro

    def SetTitulo (self, titulo):
        self.titulo = titulo

    def SetAutor (self, autor):
        self.autor = autor

    def SetISBN (self, isbn):
        self.isbn = isbn

    def SetDisponible (self, disponible):
        self.disponible = disponible

#Clase para la gestión de los libros en la Biblioteca

class InventarioLibros:
    def __init__(self):
        self.listaLibros = [] #se crea una lista para almacenar los distintos libros de la biblioteca

#Método para comprobar si la lista de libros está vacía 
    def EstaVacia(self):
        if len(self.listaLibros) != 0:
            return False
        else:
            return True

#Método para, dado un ISBN comprobar si existe en la lista algún libro con ese mismo ISBN    
    def EncuentraISBN(self,isbn):
        if not self.EstaVacia():
            for libro_lista in self.listaLibros:
                if libro_lista.isbn == isbn:
                    return  True
                
        return False
                 
#Método para buscar un libro por su ISBN y lo devuelve si lo encuentra
    def Buscar(self, isbn):
        if self.EncuentraISBN(isbn):
             for libro_lista in self.listaLibros:
                if libro_lista.isbn == isbn:
                    return libro_lista
        else:
            print("El libro que busca no esta en la biblioteca\n") 

#Método para agregar un libro al listado  si no está repetido
    def Agregar(self, libro):
        if not self.EncuentraISBN(libro.isbn):
            self.listaLibros.append(libro)
            print ("Libro agregado con exito")
        else:
            print ("El libro que intenta agregar ya esta en la biblioteca\n")

#Método para prestar un libro por ISBN  si está disponible y se encuentra en la biblioteca    
    def Prestar(self, isbn):
        libroBuscado = self.Buscar(isbn)
        if libroBuscado is not None:
                if not libroBuscado.disponible:
                    print ("El libro solicitado no está disponible en este momento\n")
                else:
                    libroBuscado.disponible = False
                    print ("Libro prestado con exito\n")
        else:
            print ("El libro solicitado no esta en la biblioteca\n ")

#Método para devolver un libro si estaba prestado
    def Devolver(self, isbn):
        libroBuscado = self.Buscar(isbn)
        if libroBuscado is not None:
            if libroBuscado.disponible == True:
                print ("Intenta devolver un libro que ya esta en la biblioteca\n ") 
            else:
                libroBuscado.disponible = True
                print ("Libro devuelto con exito\n")
        else:
            print ("El libro que intenta devolver no esta en la biblioteca\n")

#Método que muestra el listado de libros con el valor de sus correspondientes atributos
    def Mostrar(self):
        if not self.EstaVacia():
            for k in self.listaLibros:
                print(f"Titulo:  {k.GetTitulo()} Autor: {k.GetAutor()} ISBN: {k.GetAutor()} Disponibilidad: {'disponible' if k.GetDisponible() else 'no disponible'}")
        else:
            print ("No hay libros para mostrar\n")



#------------   Main  --------------    

def Menu():
    print("\n Menú de Gestión de Biblioteca")
    print("1. Agregar un nuevo libro")
    print("2. Prestar un libro")
    print("3. Devolver un libro")
    print("4. Mostrar todos los libros")
    print("5. Buscar un libro")
    print("6. Salir")

listaLibros = InventarioLibros() #Inicialización del inventario de libros

while True:
    Menu()
    try:                                                #Excepcion para validar que la opcion introducida tenga un valor valido
        opcion = int (input("Selecciona una opción: "))
    except ValueError:
        print("\nIntroduzca una opcion valida\n")
    else:
        if opcion == 1:
            print("Ingrese los datos del libro a agregar:")
            titulo = input("Titulo: ")
            autor = input ("Autor: ")
            isbn = input("ISBN: ")
            newLibro = Libro(titulo, autor,isbn)
            listaLibros.Agregar(newLibro)

        elif opcion == 2:    
            isbn = input ("Ingrese el ISBN del libro que solicita: ")
            listaLibros.Prestar(isbn)

        elif opcion == 3:
            isbn = input ("Ingrese el ISBN del libro que desea devolver: ")
            listaLibros.Devolver(isbn)

        elif opcion == 4:
            listaLibros.Mostrar()

        elif opcion == 5:
            isbn = input("Introduzca el ISBN del libro que busca: ")
            libro_buscado = listaLibros.Buscar(isbn)
            if libro_buscado is not None:
                print(f"TiTulo:  {libro_buscado.GetTitulo()} Autor: {libro_buscado.GetAutor()} ISBN: {libro_buscado.GetAutor()} Disponibilidad: {'disponible' if libro_buscado.GetDisponible() else 'no disponible'}")
                
        
        elif opcion == 6:
            print ("Salir del programa\n")
            break
        else:
            print ("Introduzca una opción válida \n")    #Si introduce un numero que no esta entre las opciones ve este mensaje
            
        
