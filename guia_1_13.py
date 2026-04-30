a = float(input("ingrese su primera nota "))
b = float(input("ingrese su segunda nota "))
c = float(input("ingrese su tercera nota "))
promedio = (a+b+c)/3
if promedio >= 4.0:
    print (f"su promedio es {promedio}, usted esta aprovado")
else:
    print (f"su promedio es{promedio}, usted esta reprovado")