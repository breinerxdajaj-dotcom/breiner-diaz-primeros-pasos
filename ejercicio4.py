
def pedir_cantidad():
    cantidad = int(input("Ingrese cuántos números va a sumar: "))
    return cantidad

def sumar_numeros(cantidad):
    total = 0
    for i in range(cantidad):
        num = int(input("Ingrese un número: "))
        total = total + num
    return total

def mostrar(total):
    print("La suma es:", total)

cant = pedir_cantidad()
resultado = sumar_numeros(cant)
mostrar(resultado)
