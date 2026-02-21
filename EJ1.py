nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
salario = input("Ingresa tu salario: ")
salario = 12

if edad>= 18:
    print(f"Hola {nombre}, tu salario anual es {salario}. Eres mayor de edad y puedes acceder a los beneficios laborales.")
else:
    print(f"Hola {nombre}, tu salario anual es {salario}. Eres menor de edad y no puedes acceder a los beneficios laborales.")
