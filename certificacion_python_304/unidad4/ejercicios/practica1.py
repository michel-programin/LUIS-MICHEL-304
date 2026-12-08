def convertir_horas():  
 try:
    minutos = int(input("ingresa los minutos:"))
    horas = minutos // 60
    restantes = minutos % 60
 except ValueError as error:
    print("error:", error)

 else:
    print("el resultado es:",horas)
    print("minutos restantes:", restantes)
 finally:
    print("programa finalizado.")
convertir_horas()