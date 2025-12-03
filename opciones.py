#**********************Zona de funciones**********************#
def mostrar_opciones():
    while True:
        print("Seleccione una opción:")
        print("1. Opción A para actualizar el sistema")
        print("2. Opción B para eliminar catalogo")
        print("3. Opción C para crear productos")
        print("4. S para Salir")
        opcion = input("Ingrese el número de la opción deseada: ")
        if opcion == 's' or opcion == 'S':
            print("Saliendo del programa.")
            break
        else:
            print("sigue dentro del do while")

def mostrar_mensaje():
    print("Programa finalizado.")
            
#**********************codigo principal**********************#

mostrar_opciones()
mostrar_mensaje()
