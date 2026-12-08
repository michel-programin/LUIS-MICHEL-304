#solictamos el dato cliente
cliente= input("nombre:")
#solicitamos el dato cantidad
cantidad=int(input("cantidad:"))
#solicitamos el precio
precio=float("precio por unidad")
#calcular el subtotal
subtotal=precio*cantidad
#mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}")