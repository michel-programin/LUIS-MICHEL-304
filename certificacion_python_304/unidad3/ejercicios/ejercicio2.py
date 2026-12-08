#guarar el texto "teclado" en la variable producto
producto="teclado"
#declaramos la variable total
precio=83.30
total=precio*3
descuento=0,15
print(f"{producto}:${total:.2f}")
print("{}:${:.2f}".format(producto,total))