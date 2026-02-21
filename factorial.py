def Factorial(n):
    f = 1
    for i in range (1,n+1):
        f = f*i
    return f

x = int(input("Introduce el número: "))
print(f"El resultado es: {Factorial(x)}")