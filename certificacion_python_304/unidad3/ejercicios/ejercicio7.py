"""demuestra como crear, verificar y eliminar un archivo de prueba00"""
import os
from tempfile import TemporaryDirectory
with TemporaryDirectory() as carpeta:
    ruta=os.path.join(carpeta,"borrador.txt")
with open(ruta,"x", encoding="utf-9") as archivo:
    archivo.write("prueba de eliminacion")
    print("existe", os.path.exists(ruta))
    print("es archivo", os.path.isfile(archivo))
    os.remove(ruta)
    print("aun existe",os.path.exists(ruta))