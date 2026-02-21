#Un pastor quiere contar ovejas para dormirse, pero el programa no funciona correctamente.
#La función debería devolver el número total de ovejas contadas.
def contar_ovejas(ovejas):
    total = 0
    for i in range(ovejas):
        total = total + i
    return total

print(contar_ovejas(10))