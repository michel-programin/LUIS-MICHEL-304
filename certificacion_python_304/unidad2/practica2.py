#luis michel cuevas cruz
def promedio(numero1,numero2,numero3):
    resultado = (numero1 + numero2 + numero3) /3
    if resultado > 10:
        raise ValueError("el promedio debe ser mayora 10")
    return resultado
numero1=float(input("ingresa el primer numero:"))
numero2=float(input("ingresa el segundo numero:"))
numero3=float(input("ingresa el tercer numero:"))
print("el promedio es:", promedio(numero1,numero2,numero3))