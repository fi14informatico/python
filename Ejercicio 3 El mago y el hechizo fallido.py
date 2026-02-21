#Un mago lanza un hechizo que debería duplicar su poder mágico, pero algo sale mal.
def lanzar_hechizo(poder):
    poder = poder * 2
    return poder

resultado = lanzar_hechizo(7)
print(f"El poder del hechizo es: {resultado}")