# Ejercicio 1 — “Caja del Kiosco”

nombre_cliente = input("Ingresa tu nombre: ")
productos = []
total = 0
total_ahorrado = 0

while(not nombre_cliente.isalpha()):
    nombre_cliente = input("Ingresa correctamente tu nombre: ")

cantidad_productos = input("Ingresa la cantidad de productos: ")

while(not cantidad_productos.isdigit() or cantidad_productos == "0"):
    cantidad_productos = input("Ingresa la cantidad de productos valida: ")

cantidad_productos = int(cantidad_productos)

for i in range(cantidad_productos):

    # Nombre
    nombre = input(f"Nombre del producto {i + 1}: ")

    while(nombre == ""):
        nombre = input(f"Ingresa un nombre valido: ")

    # Precio
    precio = input(f"Precio del producto {i + 1}: ")

    while(precio == "" or not precio.isdigit()):
        precio = input(f"Ingresa un precio valido: ")

    precio = float(precio)

    # Descuento
    descuento = input("Tiene descuento? S/N (N): ").strip().lower()

    while descuento not in ["s", "n", ""]:
        descuento = input("Ingresá 'S' o 'N': ").strip().lower()

    descuento = descuento or "n"

    # Ahorro
    ahorro = 0

    if(descuento == "s"):
        ahorro = precio * 0.1

    productos.append({
        "nombre": nombre,
        "precio": precio,
        "descuento": descuento,
        "ahorro": ahorro
    })

    # Totales
    total += precio
    total_ahorrado += ahorro


# Salida

print("------------------------------------------------------- \n")
print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {cantidad_productos} \n")


for producto in productos:
    print(f"Producto: {producto['nombre']} - Precio: {producto['precio']} - Descuento (S/N): {producto['descuento']} - Ahorro: {producto['ahorro']}")


print(f"\nTotal sin descuentos: {total}")
print(f"Total con descuentos: {total - total_ahorrado}")
print(f"Ahorro: {total_ahorrado}")
print(f"Promedio por producto: {((total - total_ahorrado) / cantidad_productos):.2f} \n")
print("------------------------------------------------------- \n")