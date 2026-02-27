# Informaciòn de la venta

cliente = input("Bienvenido/a, a continuación ingrese su nombre: ")
precio_producto = float(input("Ahora ingrese el precio de su producto: "))
cantidad_producto = int(input("¿Cuántos productos escogió? Ingrese la cantidad: "))
membresia = bool(input("¿Usted es usuario VIP? Escriba 'True' o 'False' como corresponda: "))

# condicionales


while precio_producto == int or precio_producto == str or precio_producto == bool:
    print("El valor de su producto es incorrecto")
    confirmar = input("Escriba 'si' si desea volver a intentarlo")
    if confirmar == "si":
        float(input("Ingrese nuevamente el precio de su producto: "))
    else:
        print("¡Lo sentimos! Usted no puede seguir registrando su compra")
        print("¡vuelva pronto!")
        break


# Reglas

subtotal = precio_producto * cantidad_producto

if (membresia):
    descuento = subtotal * 0.10
else:
    descuento = 0

pago_total = subtotal - descuento

    


#Resultados

print("¡Gracias por su compra! Aqui está su resumen:")
print(f"Nombre del cliente: {cliente}")
print(f"Subtotal: {subtotal}")
print(f"Descuento aplicado (si el cliente aplica): {descuento}")
print(f"Total a pagar: {pago_total}")
print("¡vuelva pronto!")

