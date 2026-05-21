def validar_votos_alfanumericos(votos):
    if votos == "":
        return False
    for letra in votos:
        if letra < "0" or letra > "9":
            return False
    return True

def validar_votos_positivos(votos):
    if votos <= 0:
        return False
    return True

def pedir_votos_partido(numero_partido):
    while True:
        votos = input(f"Ingrese la cantidad de votos para el partido {numero_partido}: ")
        if validar_votos_alfanumericos(votos):
            votos = int(votos)
            if validar_votos_positivos(votos):
                return votos
            else:
                print("Error, ingrese números mayores a cero.")
        else:
            print("Error, ingrese solo números positivos.")

def cargar_votos():
    lista_votos = []
    for i in range(1, 6):
        lista_votos.append(pedir_votos_partido(i))
    return lista_votos# Inputs.py - Funciones de validación e ingreso de datos

def pedir_opcion_menu():
    while True:
        opcion = input("Ingrese una opción: ")
        if validar_votos_alfanumericos(opcion):
            opcion = int(opcion)
            if opcion >= 1 and opcion <= 12:
                return opcion
            else:
                print("Error, ingrese una opción entre 1 y 12.")
        else:
            print("Error, ingrese solo números.")