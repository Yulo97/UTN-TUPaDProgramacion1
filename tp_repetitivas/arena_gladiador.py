# Escape Room: La Arena del Gladiador
# Ejercicio 5

# Función para validar nombre (solo letras)
def validar_nombre(nombre):
    return nombre.isalpha() and len(nombre) > 0

# Función para validar opción menú
def validar_opcion(opcion):
    return opcion.isdigit() and 1 <= int(opcion) <= 3

# Programa principal
print("--- BIENVENIDO A LA ARENA ---")
nombre = input("Nombre del Gladiador: ")
while not validar_nombre(nombre):
    nombre = input("Error: Solo se permiten letras. Nombre del Gladiador: ")

# Inicialización de estadísticas
vida_gladiador = 100  # int
vida_enemigo = 100    # int
pociones = 3          # int
dano_base_gladiador = 15  # int
dano_base_enemigo = 12    # int
turno_gladiador = True    # bool

print("=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    opcion = input("Opción: ")
    while not validar_opcion(opcion):
        opcion = input("Error: Ingrese un número válido. Opción: ")
    opcion = int(opcion)
    
    if opcion == 1:  # Ataque Pesado
        dano = dano_base_gladiador
        if vida_enemigo < 20:
            dano = dano_base_gladiador * 1.5  # float
        vida_enemigo -= dano
        print(f"¡Atacaste al enemigo por {dano} puntos de daño!")
    elif opcion == 2:  # Ráfaga Veloz
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")
    elif opcion == 3:  # Curar
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print("¡Te has curado 30 puntos de vida!")
        else:
            print("¡No quedan pociones!")
    
    # Turno del enemigo
    if vida_gladiador > 0 and vida_enemigo > 0:  # Solo si ambos vivos
        vida_gladiador -= dano_base_enemigo
        print(f"¡El enemigo te atacó por {dano_base_enemigo} puntos de daño!")

# Fin del juego
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")