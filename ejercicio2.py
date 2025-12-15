def menu():
    print("ingrese la letra a para actualizar sistema")
    
    print("ingrese la letra e para eleminar codigo")
    
    print ("ingrese la letra c para crear productos")
    
    print("ingrese la letra s para salir del programa")

def pedir_opcion():
    letra = input("ingrese una opcion ")
    return letra

def buscar_respuesta(letra):
    if letra == "s":
        print("programa finalizado ")
        
while True:
    menu()
    letra = pedir_opcion()
    buscar_respuesta(letra)
    if letra == "s" :
     break
         