print("Seleccione una opción:")
print("1. Calcular el espacio libre en disco")
print("2. Convertir MB a GB")
print("3. Convertir TB a GB")
print("4. Salir")
input("Elija una opción (1-4): ")

GB1 = input("Ingrese el espacio total en GB: ")
GB2 = input("Ingrese el espacio utilizado en GB: ")

resta = GB1-GB2

print(f"El espacio libre en disco es:{resta} GB")




