# Este es un sistema de gestión de productos para una librería, donde cada ejemplar es registrado con su título, género literario y preciO

import sqlite3

# Arranca con un listado de libros que por el momento se encuentra vacío:
listado_libros=[]


# Declaración de constantes:
nombre_db="libros.db"



# ---FUNCIONES ÚTILES---

# Funciones de validación

# Validación para que en un campo donde se espera recibir una cadena de texto no quede vacío por el usuario

def campo_no_vacio(nombre_campo):
    while True:
        input_campo=input(f"Ingrese el {nombre_campo}: ").strip().title()
        if not input_campo:
            print(f"{nombre_campo} no puede quedar vacío, por favor introduzca una respuesta")
        else:
            return input_campo


# Validación para que en un campo donde se espera recibir por parte del usuario un número entero no sea completado con otro tipo de dato
def validacion_numero(nombre_campo):
    while True:
        ingreso_numerico=input(f"Ingrese {nombre_campo}: ")
        if ingreso_numerico.isdigit():
            return int(ingreso_numerico)
        else:
            print(f"El valor ingresado {ingreso_numerico} debe ser un número. Intente nuevamente")




# Funciones que trabajen con la BASE DE DATOS donde se encuentra el catálogo de productos (libros)
# Para inicializar la base de datos y crear la tabla:

def inicializar_db():
    conexion = None
    try:
        conexion=sqlite3.connect(nombre_db)
        cursor=conexion.cursor()
        query= """
            CREATE TABLE IF NOT EXISTS libros (
            id_libro INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio INTEGER NOT NULL,
            cantidad INTEGER NOT NULL
            )   
            """
        cursor.execute(query)
        conexion.commit()
        print ("La Base de Datos se ha inicializado")
    except sqlite3.Error as error:
        if conexion:
            conexion.rollback()
        print ("Ha ocurrido un error al querer iniciarse la Base de Datos")
    finally:
        if conexion:
            conexion.close()


# Para agregar (= insetar) un nuevo producto a la base de datos:

def crear_libro_db(titulo, categoria, precio, cantidad):
    conexion = None
    try:
        conexion=sqlite3.connect(nombre_db)
        cursor=conexion.cursor()
        query= """
            INSERT INTO libros (titulo, categoria, precio, cantidad)
            VALUES (?, ?, ?, ?)
        """
        parametros=(titulo, categoria, precio, cantidad)
        cursor.execute(query, parametros)
        conexion.commit()
        return True
    except sqlite3.Error as error:
        if conexion:
            conexion.rollback()
            print ("Ha ocurrido un error")
    finally:
        if conexion:
            conexion.close()




# Función para bucar un libro en particular:
def buscar_ejemplar_db():
    conexion=sqlite3.connect(nombre_db)
    cursor=conexion.cursor()
    consulta_sql="""
        SELECT id_libro, titulo, categoria, precio, cantidad FROM libros        
    """
    cursor.execute(consulta_sql)
    libros=cursor.fetchall()
    conexion.close()
    return libros

def buscar_ejemplar_filtrado_db(titulo, categoria):
    conexion = sqlite3.connect(nombre_db)
    cursor = conexion.cursor()
    
    consulta_sql = """
        SELECT id_libro, titulo, categoria, precio, cantidad FROM libros    
        WHERE (titulo LIKE ? OR ? = '')
        AND (categoria LIKE ? OR ? = '')    
    """
    filtro_titulo = f"%{titulo}%"
    filtro_categoria = f"%{categoria}%"
    
    parametros = (filtro_titulo, titulo, filtro_categoria, categoria)
    
    cursor.execute(consulta_sql, parametros)
    libros = cursor.fetchall()
    conexion.close()
    
    return libros

def consultar_stock_db(cantidad_minima):
    conexion = sqlite3.connect(nombre_db)
    cursor = conexion.cursor()
    
    consulta_sql = """
        SELECT id_libro, titulo, categoria, precio, cantidad FROM libros    
        WHERE cantidad <= ?
    """
    parametros = (cantidad_minima,)
    
    cursor.execute(consulta_sql, parametros)
    libros = cursor.fetchall()
    conexion.close()
    
    return libros


def buscar_ejemplar_id_db(id_libro):
    conexion=sqlite3.connect(nombre_db)
    cursor=conexion.cursor()
    consulta_sql="""
        SELECT id_libro, titulo, categoria, precio, cantidad FROM libros
        WHERE id_libro = ?
    """
    parametros=(id_libro,)
    cursor.execute(consulta_sql, parametros)
    libro=cursor.fetchone()
    conexion.close()
    return libro
    


# Función para eliminar un libro del catálogo
def eliminar_libro_db(id_libro):
    try:
        conexion=sqlite3.connect(nombre_db)
        cursor=conexion.cursor()
        consulta_sql="""
            DELETE FROM libros
            WHERE id_libro = ?
        """
        parametros=(id_libro,)
        cursor.execute(consulta_sql,parametros)
        conexion.commit()
        filas_afectadas=cursor.rowcount
        registro_eliminado=filas_afectadas>0
        return registro_eliminado

    except sqlite3.Error as error:
        conexion.rollback()
        print("Error al querer eliminar un libro del catálogo")
        return False
    finally:
        conexion.close()




# Función para actualizar el catálogo de libros disponibles en la librería:
def actualizar_catalogo_db(id_libro, titulo, categoria, precio, cantidad):
    try:
        conexion=sqlite3.connect(nombre_db)
        cursor=conexion.cursor()
        consulta_sql="""
            UPDATE libros
            SET titulo = ?, categoria = ?, precio = ?, cantidad = ?
            WHERE id_libro = ?
        """
        parametros = (titulo, categoria, precio, cantidad, id_libro)
        cursor.execute(consulta_sql, parametros)
        conexion.commit()
        filas_afectadas=cursor.rowcount
        return filas_afectadas>0
    except sqlite3.Error as error:
        conexion.rollback()
        print("Sucedió un error al intentar eliminar un libro del registro")
        return False
    finally:
        conexion.close()



# ---Funciones propias del sistema---

# ---Mostrar el menú y permitir al usuario elegir una opción---

def seleccionar_opcion():
    menu = """
    === MENÚ DE OPCIONES ===
    1. Consultar el catálogo de libros
    2. Buscar un libro
    3. Agregar un ejemplar al catálogo
    4. Eliminar un ejemplar
    5. Editar catálogo
    6. Consultar stock crítico
    7. Salir del programa
    """
    print(menu)
    elegir_opcion=input("Seleccione una opción del 1-7: ")
    return elegir_opcion



def agregar_libro ():
    print("\n\nUN NUEVO LIBRO SERÁ AGREGADO AL CATÁLOGO")
    titulo=campo_no_vacio("Título")
    categoria=campo_no_vacio("Categoria")
    precio=validacion_numero("Precio")   
    cantidad=validacion_numero("Cantidad")   
    resultado=crear_libro_db(titulo, categoria, precio, cantidad)
    if resultado:
        print ("Acción realizada exitosamente")
    else:
        print ("La acción solicitada no se puedo realizar")


def mostrar_catalogo():
    libros = buscar_ejemplar_db()
    if len (libros) == 0:
        print("\nEl catálogo de libros se encuentra vacío")
    else:
        print(f"\nCatálogo de libros {len(libros)}:")
        print(f"{'ID':<5} | {'Titulo':<20} | {'Categoria':<15} | {'Precio':<4} | {'Cantidad':<4}")
        print("-"*70)
        for libro in libros:
           print(f"{libro[0]:<5} | {libro[1]:<20} | {libro[2]:<15} | {libro[3]:<4} | {libro[4]:<4}")


def consultar_stock_critico():
    cantidad_minima=input("Ingrese la cantidad crítica: ")
    libros = consultar_stock_db(cantidad_minima)
    if len (libros) == 0:
        print("\nEl catálogo de libros se encuentra vacío")
    else:
        print(f"\nLibros con stock crítico menor o igual a {cantidad_minima}:")
        print(f"{'ID':<5} | {'Titulo':<20} | {'Categoria':<15} | {'Precio':<4} | {'Cantidad':<4}")
        print("-"*70)
        for libro in libros:
           print(f"{libro[0]:<5} | {libro[1]:<20} | {libro[2]:<15} | {libro[3]:<4} | {libro[4]:<4}")


def buscar_libro():
    print("\nProcesando la búsqueda de libro")
    titulo_buscado=input("Ingrese el título del libro que desea buscar (puede dejar en blanco): ")
    categoria_buscado=input("Ingrese la categoría del libro que desea buscar (puede dejar en blanco): ")
    libros = buscar_ejemplar_filtrado_db(titulo_buscado,categoria_buscado)
    for libro in libros:
        print(f"Libro encontrado: {libro[1]} - Categoría: {libro[2]} - Precio: {libro[3]} - Cantidad: {libro[4]}")



def eliminar_libro():
    libros= buscar_ejemplar_db()
    if len(libros)==0:
        print ("El catálogo se encuentra vacío, no hay libros para eliminar")
    else:
        for libro in libros:
            print (f"Id: {libro[0]} - Título {libro[1]} - Categoría {libro[2]} - Precio {libro[3]} - Cantidad {libro[4]}")
        id_eliminar=validacion_numero("id del libro a eliminar")
        libro=buscar_ejemplar_id_db(id_eliminar)
        if not libro:
            print("No existe libro con ese valor de Id")
        else:
            confirmacion=input("¿Confirma que desea eliminar el libro? S/N").lower().strip()
            if confirmacion == "s":
                libro_eliminado=eliminar_libro_db(id_eliminar)
                if libro_eliminado:
                    print(f"El libro con Id {id_eliminar} fue eliminado")
                else:
                    print ("No se pudo eliminar el ejemplar")
            else:
                print ("Acción no realizada")



def actualizar_libro():
    libros=buscar_ejemplar_db()
    if len(libros)== 0:
        print ("El catálogo se encuentra vacío, no hay películas para actualizar")
        return
    for libro in libros:
        print(f"Id: {libro[0]} - Título: {libro[1]} - Categoría: {libro[2]} - Precio: {libro[3]} - Cantidad: {libro[4]}")
    id_libro=validacion_numero("Id del libro a actualizar")
    libro= buscar_ejemplar_id_db(id_libro)
    if not libro:
        print("No existe libro con ese número de Id")
        return
    
    print("Ingrese los nuevos datos del ejemplar que desea actualizar")
    titulo=campo_no_vacio("titulo")
    categoria=campo_no_vacio("Categoria")
    precio=validacion_numero("Precio")
    cantidad=validacion_numero("Cantidad")

    libro_actualizado=actualizar_catalogo_db(id_libro, titulo, categoria, precio, cantidad)
    if libro_actualizado:
        print("El libro con Id {id_libro} ha sido actualizado con éxito")
    else:
        print("No se ha podido realizar la actualización solicitada")



#def reporte precio



# Función para la estructura troncal del programa:
def main():
    inicializar_db()
    print ("*** Bienvenido/a al sistema de gestión de Librerías La Argentina ***\n")
    while True:
        elegir_opcion=seleccionar_opcion()
        match elegir_opcion:
            case "1":
                mostrar_catalogo()
          
            case "2":
                buscar_libro()
        
            case "3":
                agregar_libro()
        
            case "4":
                eliminar_libro()

            case "5":
                actualizar_libro()
            
            case "6":
                consultar_stock_critico()

            case "7":
                print ("\n\nGracias, ¡hasta la próxima!")
                break              
            case _:
                print ("Error, debe elegir una opción del 1 al 7")


if __name__ == '__main__':
    main()


# Listado de libros original en la Pre-entrega del proyecto
#Para cada libro debe contener nombre, categoría y precio
#libro_1=["Ficciones","Ficción", int(32000)]
#libro_2=["Cien años de soledad", "Realismo mágico", int(29000)]
#libro_3=["El túnel", "Novela", int(49000)]
#libro_4=["Toda Mafalda", "Comic", int(50000)]
#libro_5=["El Martín Fierro", "Poesía gauchesca", int(23000)]
#libro_6=["La metamorfosis", "Ficción", int(18000)]
#libro_7=["El reino del revés", "Infantil", int(25000)]
#libro_8=["Rayuela", "Novela", int(35000)]
#libro_9=["El alquimista", "Autoayuda", int(31000)]
#libro_10=["El principito", "Infantil", int(30000)]
#catalogo_libros=[]
