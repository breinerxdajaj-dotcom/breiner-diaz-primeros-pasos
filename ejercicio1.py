
def es_positivo(numero):
    return numero > 0


def es_negativo(numero):
    
    return numero < 0


def es_cero(numero):
    return numero == 0


numero = float(input("ingrese un número: "))
if es_positivo(numero):
    print("El número es positivo.")
    
elif es_negativo(numero):
    print("El número es negativo.")
    