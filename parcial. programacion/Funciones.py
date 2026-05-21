def calcular_total_votos(lista_votos):
    total = 0
    for votos in lista_votos:
        total = total + votos
    return total

def calcular_porcentaje(votos, total):
    return (votos * 100) / total

def calcular_promedio(lista_votos):
    total = calcular_total_votos(lista_votos)
    return total / len(lista_votos)

def mostrar_votos(lista_votos):
    total = calcular_total_votos(lista_votos)
    print("\n--- Listado de partidos ---")
    for i in range(len(lista_votos)):
        porcentaje = calcular_porcentaje(lista_votos[i], total)
        print("Partido " + str(i + 1) + ": " + str(lista_votos[i]) + " votos (" + str(round(porcentaje, 2)) + "%)")
    print("Total de votos: " + str(total))
    print("Cantidad de partidos: " + str(len(lista_votos)))

def partidos_menos_porcentaje(lista_votos, limite):
    total = calcular_total_votos(lista_votos)
    porcentaje_acumulado = 0
    encontrado = False
    print("\n--- Partidos con menos del " + str(limite) + "% ---")
    for i in range(len(lista_votos)):
        porcentaje = calcular_porcentaje(lista_votos[i], total)
        if porcentaje < limite:
            print("Partido " + str(i + 1) + ": " + str(lista_votos[i]) + " votos (" + str(round(porcentaje, 2)) + "%)")
            porcentaje_acumulado = porcentaje_acumulado + porcentaje
            encontrado = True
    if encontrado:
        print("Porcentaje acumulado: " + str(round(porcentaje_acumulado, 2)) + "%")
    else:
        print("Error: No hay partidos con menos del " + str(limite) + "% de los votos.")

def partidos_mas_votos(lista_votos, limite):
    total = calcular_total_votos(lista_votos)
    suma = 0
    cantidad = 0
    encontrado = False
    print("\n--- Partidos con mas de " + str(limite) + " votos ---")
    for i in range(len(lista_votos)):
        porcentaje = calcular_porcentaje(lista_votos[i], total)
        if lista_votos[i] > limite:
            print("Partido " + str(i + 1) + ": " + str(lista_votos[i]) + " votos (" + str(round(porcentaje, 2)) + "%)")
            suma = suma + lista_votos[i]
            cantidad = cantidad + 1
            encontrado = True
    if encontrado:
        print("Suma de votos: " + str(suma))
        print("Cantidad de partidos: " + str(cantidad))
        print("Promedio de votos: " + str(round(suma / cantidad, 2)))
    else:
        print("Error: No hay partidos con mas de " + str(limite) + " votos.")

def partidos_sobre_promedio(lista_votos):
    total = calcular_total_votos(lista_votos)
    promedio = calcular_promedio(lista_votos)
    porcentaje_acumulado = 0
    encontrado = False
    print("\n--- Partidos sobre el promedio ---")
    for i in range(len(lista_votos)):
        porcentaje = calcular_porcentaje(lista_votos[i], total)
        if lista_votos[i] > promedio:
            print("Partido " + str(i + 1) + ": " + str(lista_votos[i]) + " votos (" + str(round(porcentaje, 2)) + "%)")
            porcentaje_acumulado = porcentaje_acumulado + porcentaje
            encontrado = True
    if encontrado:
        print("Promedio general: " + str(round(promedio, 2)))
        print("Porcentaje acumulado: " + str(round(porcentaje_acumulado, 2)) + "%")
    else:
        print("Error: No hay partidos por encima del promedio.")

def partido_menos_votado(lista_votos):
    total = calcular_total_votos(lista_votos)
    minimo = lista_votos[0]
    for i in range(len(lista_votos)):
        if lista_votos[i] < minimo:
            minimo = lista_votos[i]
    print("\n--- Partido menos votado ---")
    for i in range(len(lista_votos)):
        if lista_votos[i] == minimo:
            porcentaje = calcular_porcentaje(lista_votos[i], total)
            print("Partido " + str(i + 1) + ": " + str(lista_votos[i]) + " votos (" + str(round(porcentaje, 2)) + "%)")

def verificar_segunda_vuelta(lista_votos):
    total = calcular_total_votos(lista_votos)
    segunda_vuelta = True
    ganador = 0
    for i in range(len(lista_votos)):
        porcentaje = calcular_porcentaje(lista_votos[i], total)
        if porcentaje > 50:
            segunda_vuelta = False
            ganador = i
    print("\n--- Segunda vuelta ---")
    if segunda_vuelta:
        print("Debe realizarse una segunda vuelta electoral.")
    else:
        print("No debe realizarse una segunda vuelta electoral.")
        porcentaje_ganador = calcular_porcentaje(lista_votos[ganador], total)
        print("Partido ganador " + str(ganador + 1) + ": " + str(lista_votos[ganador]) + " votos (" + str(round(porcentaje_ganador, 2)) + "%)")

def hardcodear_vector():
    lista_votos = [888, 555, 333, 1850, 999, 777, 1400, 180, 2500, 60]
    return lista_votos

def ordenar_partidos_por_nombre():
    lista_nombres = ["Frente UTN", "Alianza Scarafilo", "La libertad de Baus", "Unidad de Python", "Frente de Java"]
    n = len(lista_nombres)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista_nombres[j] > lista_nombres[j + 1]:
                auxiliar = lista_nombres[j]
                lista_nombres[j] = lista_nombres[j + 1]
                lista_nombres[j + 1] = auxiliar
    print("\n--- Partidos ordenados alfabeticamente ---")
    for i in range(len(lista_nombres)):
        print(str(i + 1) + ". " + lista_nombres[i])