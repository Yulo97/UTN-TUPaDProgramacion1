# Escape Room: La Bóveda
# Ejercicio 4

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0  # Para regla anti-spam

# Función para validar nombre (solo letras)
def validar_nombre(nombre):
    return nombre.isalpha() and len(nombre) > 0

# Función para mostrar estado
def mostrar_estado():
    print(f"\nEstado actual:")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    print(f"Alarma: {'Activada' if alarma else 'Desactivada'}")
    print(f"Código parcial: {codigo_parcial}")

# Función para validar opción menú
def validar_opcion(opcion):
    return opcion.isdigit() and 1 <= int(opcion) <= 3

# Función para validar número 1-3
def validar_numero_riesgo(num):
    return num.isdigit() and 1 <= int(num) <= 3

# Programa principal
agente = input("Ingrese nombre del agente (solo letras): ")
while not validar_nombre(agente):
    agente = input("Error: Solo se permiten letras. Ingrese nombre del agente: ")

print(f"Bienvenido, agente {agente}. ¡Comienza el escape!")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):
    mostrar_estado()
    print("\nMenú de acciones:")
    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")
    
    opcion = input("Elija opción (1-3): ")
    while not validar_opcion(opcion):
        opcion = input("Opción inválida. Elija opción (1-3): ")
    opcion = int(opcion)
    
    if opcion == 1:  # Forzar cerradura
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1
        if energia < 40:
            num = input("Riesgo de alarma. Elija un número (1-3): ")
            while not validar_numero_riesgo(num):
                num = input("Número inválido. Elija un número (1-3): ")
            if int(num) == 3:
                alarma = True
        if forzar_seguidas >= 3:
            alarma = True
            print("¡La cerradura se trabó! Alarma activada.")
        else:
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Cerradura forzada!")
        if opcion != 1:  # Si elige otra opción, resetear racha
            forzar_seguidas = 0
    elif opcion == 2:  # Hackear panel
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0  # Reset racha
        print("Hackeando panel...")
        for i in range(4):
            codigo_parcial += "AAAA"  # Sumar más para alcanzar len >=8
            print(f"Paso {i+1}/4: Código parcial: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Cerradura hackeada!")
    elif opcion == 3:  # Descansar
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100
        if alarma:
            energia -= 10
        forzar_seguidas = 0  # Reset racha
        print("Descansando...")

# Condiciones de fin
if cerraduras_abiertas == 3:
    print("\n¡VICTORIA! Has abierto todas las cerraduras.")
elif energia <= 0:
    print("\nDERROTA: Te quedaste sin energía.")
elif tiempo <= 0:
    print("\nDERROTA: Se acabó el tiempo.")
elif alarma and tiempo <= 3:
    print("\nDERROTA: Sistema bloqueado por alarma.")