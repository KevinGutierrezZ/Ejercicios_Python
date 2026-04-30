print ("sistema de ingreso de datos") 

while True:
    print ("Menu")
    print ("1.- Ingreso de datos")
    print ("2.- Imprimir datos")
    print ("3.- Salir")
    opcion = int(input("¿Que desea hacer? "))
    if opcion == 1:
        nombre = input("Ingrese su nombre por favor: ")
        edad = int(input("Ingrese su edad: "))
        correo = input("Ingrese su correo electronico: ")
    elif opcion == 2:
        print ("Imprimiendo datos...")
        print (nombre)
        print (edad)
        print (correo)
    elif opcion == 3:
        print ("Saliendo del programa...")
        break
    else:
        print ("Opcion no valida")
    