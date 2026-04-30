nota = float(input("ingrese su nota "))
if nota <= 4.0:
    print("usted esta reprovado")
elif nota >= 4.0 and nota <=5.9:
    print ("usted esta aprovado")
elif nota >=6.0 and nota <=7.0:
    print("usted esta destacado")
else:
    print ("nota no valida")