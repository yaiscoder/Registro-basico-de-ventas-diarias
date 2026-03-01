# Nombre del cliente
cliente = input("¡Bienvenido/a! A continuacion escriba su nombre: ")

# Precio del producto
precio_producto = float(input("Escriba el precio de su producto: "))
while precio_producto <= 0:
    print("El dato ingresado no puede ser negativo")
    confirmar = input("Escriba 'si' si desea intentarlo de nuevo: ")
    if confirmar == "si":
        precio_producto = float(input("Escriba el precio de su producto: "))
    else: 
        print("¡Lo sentimos! Usted no puede seguir registrando su compra")
        print("¡Vuelva pronto!")
        break

# Cantidad de los productos comprados
cantidad_producto = int(input("Ingrese ahora la cantidad de productos escogidos: "))
while cantidad_producto <= 0:
    print("El dato ingresado no puede ser negativo")
    confirmar_1 = input("Escriba 'si' si desea intentarlo de nuevo: ")
    if confirmar_1 == "si":
        cantidad_producto = int(input("Escriba la cantidad escogida de sus productos: "))
    else: 
        print("¡Lo sentimos! Usted no puede seguir registrando su compra")
        print("¡Vuelva pronto!")
        break

# Confirmación membresia VIP
membresia = bool(input("¿Usted es usuario VIP? Escriba 'True' de lo contrario de un 'enter': "))

# Reglas
subtotal = precio_producto * cantidad_producto

if (membresia):
    descuento = subtotal * 0.10
else:
    descuento = 0

pago_total = subtotal - descuento

print("¡Gracias por su compra! Aqui está su resumen:")
print(f"Nombre del cliente: {cliente}")
print(f"Subtotal: {subtotal}")
print(f"Descuento aplicado (si el cliente aplica): {descuento}")
print(f"Total a pagar: {pago_total}")
print("¡vuelva pronto!")