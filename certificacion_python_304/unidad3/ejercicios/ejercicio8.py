"""intentar eliminar un archivo y avisa si el archivo"""
import os
try:
    os.remove("borrador.txt")
except FileExistsError:
    print("el archivo ya no existe")
