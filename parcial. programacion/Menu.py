from Funciones import mostrar_votos, partidos_menos_porcentaje, partidos_mas_votos, partidos_sobre_promedio, partido_menos_votado, verificar_segunda_vuelta, hardcodear_vector, ordenar_partidos_por_nombre
from Inputs import cargar_votos, pedir_opcion_menu

def ejecutar_menu():
    lista_votos = []
    opcion = -1
    while opcion != 0:
        print("\n--- SISTEMA DE GESTION DE ELECCIONES ---")
        print("1.  Cargar votos")
        print("2.  Mostrar votos")
        print("3.  Partidos con menos del 10%")
        print("4.  Partidos con menos del 15%")
        print("5.  Partidos con menos del 20%")
        print("6.  Partidos con mas de 500 votos")
        print("7.  Partidos con mas de 1000 votos")
        print("8.  Partidos sobre el promedio")
        print("9.  Partido menos votado")
        print("10. Verificar segunda vuelta")
        print("11. Hardcodear vector")
        print("12. Ordenar partidos por nombre")
        print("0.  Salir")
        opcion = pedir_opcion_menu()
        if opcion != 1 and opcion != 12 and opcion != 0 and len(lista_votos) == 0:
            print("Error: primero debe cargar los votos (opcion 1).")
            input("Presione Enter para continuar...")
        elif opcion == 1:
            lista_votos = cargar_votos()
        elif opcion == 2:
            mostrar_votos(lista_votos)
        elif opcion == 3:
            partidos_menos_porcentaje(lista_votos, 10)
        elif opcion == 4:
            partidos_menos_porcentaje(lista_votos, 15)
        elif opcion == 5:
            partidos_menos_porcentaje(lista_votos, 20)
        elif opcion == 6:
            partidos_mas_votos(lista_votos, 500)
        elif opcion == 7:
            partidos_mas_votos(lista_votos, 1000)
        elif opcion == 8:
            partidos_sobre_promedio(lista_votos)
        elif opcion == 9:
            partido_menos_votado(lista_votos)
        elif opcion == 10:
            verificar_segunda_vuelta(lista_votos)
        elif opcion == 11:
            lista_votos = hardcodear_vector()
            print("Vector hardcodeado correctamente.")
        elif opcion == 12:
            ordenar_partidos_por_nombre()
        elif opcion == 0:
            print("Saliendo del sistema...")