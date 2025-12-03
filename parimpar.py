#*********************zona de funciones**************************#
def verificarNumero(n):
    while n!=0:
        n = pedirNumero()
        if n%2==0:
            print("numero par")
        else:
            print("numero impar")


def pedirNumero():
    print ("digite un numero")
    num = int(input())
    return num

def finalizar():
    print("finalizó programa")
#**********************zona de codigo principal*******************#

numero = 1
verificarNumero(numero)
finalizar()
