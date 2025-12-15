
def pedir_numero():
    num = int(input("Ingrese un número: "))
    return num

def verificar(num):
    if num % 2 == 0:
        return "El número es par"
    else:
        return "El número es impar"

def mostrar(texto):
    print(texto)

numero = pedir_numero()
resultado = verificar(numero)
mostrar(resultado)