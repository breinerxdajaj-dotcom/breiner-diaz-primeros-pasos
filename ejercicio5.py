
def pedir_numero():
    return int(input("Digite un número del 1 al 12: "))

def mostrar_mes(num):
    if num == 1:
        print("Enero")
    if num == 2:
        print("Febrero")
    if num == 3:
        print("Marzo")
    if num == 4:
        print("Abril")
    if num == 5:
        print("Mayo")
    if num == 6:
        print("Junio")
    if num == 7:
        print("Julio")
    if num == 8:
        print("Agosto")
    if num == 9:
        print("Septiembre")
    if num == 10:
        print("Octubre")
    if num == 11:
        print("Noviembre")
    if num == 12:
        print("Diciembre")

def fin():
    print("Programa finalizado")

numero = pedir_numero()
mostrar_mes(numero)
fin()