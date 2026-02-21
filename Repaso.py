def notas():
    nombre = input("Escribe tu nombre: ")
    módulo = input("Escribe el modulo: ")
    nota = int(input("Escribe tu nota: "))
    if nota >= 0 and nota <= 4:
        print(f" El estudiante {nombre} ha sacado un insuficiente en el módulo de Python.")
    elif nota == 5:
        print(f" El estudiante {nombre} ha sacado un suficiente en el módulo de Python.")
    elif nota == 6:
        print(f" El estudiante {nombre} ha sacado un bien en el módulo de Python.")
    elif nota == 7 or nota == 8:
        print(f" El estudiante {nombre} ha sacado un notable en el módulo de Python.")
    elif nota == 9 or nota == 10:
        print(f" El estudiante {nombre} ha sacado un sobresaliente en el módulo de Python.")
    else:
        print("Nota invalida")

opcion = int(input("Escribe tu opcion: "))
while opcion != 3:
    if opcion == 1:
        notas()