import os

def navega_ra():
    print(os.getcwd())
    os.chdir("C:/Users/2smr/Desktop/Gestión de archivos automatizada/Subcarpeta")
    print(os.getcwd())

navega_ra()

def navega_rr():
    os.chdir("C:/Users/2smr/Desktop")
    print(os.getcwd)
    os.chdir("./Gestión de archivos automatizada/subcarpeta")

navega_rr()

def listar_archivos():
    data = os.listdir()
    for x in data:
        print(x)

listar_archivos()

def renombrar_archivos():
    os.chdir("C:/Users/2smr/Desktop/Gestión de archivos automatizada/Subcarpeta")

    for file in os.listdir():
        name, ext = os.path.splitext(file)
        new_name = f"new-{name}{ext}"

        os.rename(file, new_name)

renombrar_archivos()


