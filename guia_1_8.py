precio_total = int(input("por favor ingrese el monto total de su compra "))
if precio_total > 50000:
    descuento = precio_total*0.10
    precio_descuento = precio_total - descuento
    print (f"el total a pagar es {precio_descuento}")
else:
    print (f"el total a pagar es {precio_total}")