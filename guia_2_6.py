nota_1 = float(input("ingrese su primera nota "))
nota_2 = float(input("ingrese su segunda nota "))
nota_3 = float(input("ingrese su tercera nota "))
promedio = (nota_1+nota_2+nota_3)/3
print (f"su promedio es {promedio}")
if promedio >= 4.0:
    print ("usted esta aprovado")
else:
    print ("usted esta reprovado")