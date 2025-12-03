#**********************Zona de funciones**********************#
def obtenerNumero():
    print("Ingrese un numero entero")
    n = int(input())
    return n

def identificarNumero(n):
    if n > 0:
        return "Positivo"
    elif n < 0:
        return "Negativo"
    else:
        return "Neutro"

#**********************codigo principal**********************#
numero = obtenerNumero()
resultado = identificarNumero(numero)
print("El numero es:", resultado)
