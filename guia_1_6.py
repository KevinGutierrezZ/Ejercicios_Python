print ("CALCULADORA")
print ("1.- SUMA")
print ("2.- RESTA")
print ("3.- MULTRIPLICACION")
print ("4.- DIVISION")
print ("5.- SALIR")
operacion = int(input("ingrese la opcion deseada "))
if operacion == 1:
    print ("SUMA")
    num_1 = int(input("ingrese su primer numero"))
    num_2 = int(input("ingrese su segundo numero"))
    resultado = num_1+num_2
    print (f"el resultado de la suma es {resultado}")
elif operacion == 2:
    print("RESTA")
    num_1 = int(input("ingrese su primer numero"))
    num_2 = int(input("ingrese su segundo numero"))
    resultado = num_1-num_2
    print (f"el resultado de su resta es {resultado}")
elif operacion == 3:
    print ("MULTRIPLICACION")
    num_1 = int(input("ingrese su primer numero"))
    num_2 = int(input("ingrese su segundo numero"))
    resultado = num_1*num_2
    print (f"el resultado de su multriplicacion es {resultado}")
elif operacion == 4:
    print ("DIVISION")
    num_1 = int(input("ingrese su primer numero"))
    num_2 = int(input("ingrese su segundo numero"))
    if num_2 == 0:
        print ("no se puede dividir por cero")
    else:
        resultado = num_1/num_2
        print (f"el resultado de su division es {resultado}")
elif operacion == 5:
    print ("saliendo de calculadora...")
else:
    print ("opcion no valida")