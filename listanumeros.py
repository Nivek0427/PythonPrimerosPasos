#**********************+++zona de funciones*****************
def pedirCantidadNumeros():
    cant=int(input("digite la cantidad de numeros a sumar"))
    return cant

def sumarNumeros(c):
    sum=0
    for i in range(c):
        print("Digite numero"+str(i+1)+":")
        n = int(input())
        sum= sum+ n
    
    return sum

def mostrarMensaje(s):
    print("sumatoria es: "+str(suma))


#***********************codigo principal****************************
suma = 0
cantidad = pedirCantidadNumeros()
suma = sumarNumeros(cantidad)
mostrarMensaje(suma)

