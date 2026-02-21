print("1. Notas")
print("2. Contar")
print("3. Salir")
opcion = int(input("Seleccione una opcion: "))

if opcion == 1:
def notas():
    nom = input("Introduce el nombre del alumno: ")
    nota = input("Introduce la nota: ")
    if nota >= 0 and nota <= 4:
        print(f" El estudiante {nom} ha sacado un insuficiente en el modulo de Python")
    
notas()