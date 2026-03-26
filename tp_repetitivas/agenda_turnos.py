# Agenda de Turnos con Nombres (sin listas)
# Ejercicio 3 - Alta

# Inicialización de turnos
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

# Función para validar nombre (solo letras)
def validar_nombre(nombre):
    return nombre.isalpha() and len(nombre) > 0

# Función para elegir día
def elegir_dia():
    while True:
        dia = input("Elija día (1=Lunes, 2=Martes): ")
        if dia.isdigit():
            dia = int(dia)
            if dia == 1 or dia == 2:
                return dia
        print("Día inválido. Debe ser 1 o 2.")

# Función para verificar si nombre ya existe en el día
def nombre_existe(dia, nombre):
    if dia == 1:
        return nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4
    elif dia == 2:
        return nombre == martes1 or nombre == martes2 or nombre == martes3

# Función para encontrar primer espacio libre
def primer_libre(dia):
    if dia == 1:
        if lunes1 == "":
            return "lunes1"
        elif lunes2 == "":
            return "lunes2"
        elif lunes3 == "":
            return "lunes3"
        elif lunes4 == "":
            return "lunes4"
    elif dia == 2:
        if martes1 == "":
            return "martes1"
        elif martes2 == "":
            return "martes2"
        elif martes3 == "":
            return "martes3"
    return None

# Función para asignar turno
def asignar_turno(dia, nombre):
    global lunes1, lunes2, lunes3, lunes4, martes1, martes2, martes3
    libre = primer_libre(dia)
    if libre:
        if libre == "lunes1":
            lunes1 = nombre
        elif libre == "lunes2":
            lunes2 = nombre
        elif libre == "lunes3":
            lunes3 = nombre
        elif libre == "lunes4":
            lunes4 = nombre
        elif libre == "martes1":
            martes1 = nombre
        elif libre == "martes2":
            martes2 = nombre
        elif libre == "martes3":
            martes3 = nombre
        print(f"Turno reservado para {nombre} en { 'Lunes' if dia == 1 else 'Martes' }.")
    else:
        print("No hay turnos disponibles para ese día.")

# Función para cancelar turno
def cancelar_turno(dia, nombre):
    global lunes1, lunes2, lunes3, lunes4, martes1, martes2, martes3
    if dia == 1:
        if lunes1 == nombre:
            lunes1 = ""
            print("Turno cancelado.")
            return
        elif lunes2 == nombre:
            lunes2 = ""
            print("Turno cancelado.")
            return
        elif lunes3 == nombre:
            lunes3 = ""
            print("Turno cancelado.")
            return
        elif lunes4 == nombre:
            lunes4 = ""
            print("Turno cancelado.")
            return
    elif dia == 2:
        if martes1 == nombre:
            martes1 = ""
            print("Turno cancelado.")
            return
        elif martes2 == nombre:
            martes2 = ""
            print("Turno cancelado.")
            return
        elif martes3 == nombre:
            martes3 = ""
            print("Turno cancelado.")
            return
    print("Nombre no encontrado en ese día.")

# Función para ver agenda del día
def ver_agenda(dia):
    if dia == 1:
        print("Agenda Lunes:")
        print(f"Turno 1: {lunes1 if lunes1 else '(libre)'}")
        print(f"Turno 2: {lunes2 if lunes2 else '(libre)'}")
        print(f"Turno 3: {lunes3 if lunes3 else '(libre)'}")
        print(f"Turno 4: {lunes4 if lunes4 else '(libre)'}")
    elif dia == 2:
        print("Agenda Martes:")
        print(f"Turno 1: {martes1 if martes1 else '(libre)'}")
        print(f"Turno 2: {martes2 if martes2 else '(libre)'}")
        print(f"Turno 3: {martes3 if martes3 else '(libre)'}")

# Función para resumen general
def resumen_general():
    ocupados_lunes = sum(1 for t in [lunes1, lunes2, lunes3, lunes4] if t)
    disponibles_lunes = 4 - ocupados_lunes
    ocupados_martes = sum(1 for t in [martes1, martes2, martes3] if t)
    disponibles_martes = 3 - ocupados_martes
    
    print("Resumen General:")
    print(f"Lunes: {ocupados_lunes} ocupados, {disponibles_lunes} disponibles")
    print(f"Martes: {ocupados_martes} ocupados, {disponibles_martes} disponibles")
    
    if ocupados_lunes > ocupados_martes:
        print("Día con más turnos: Lunes")
    elif ocupados_martes > ocupados_lunes:
        print("Día con más turnos: Martes")
    else:
        print("Empate en turnos ocupados")

# Programa principal
operador = input("Ingrese nombre del operador (solo letras): ")
while not validar_nombre(operador):
    operador = input("Nombre inválido. Ingrese nombre del operador (solo letras): ")

print(f"Bienvenido, {operador}.")

while True:
    print("\nMenú:")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Elija opción: ")
    if opcion.isdigit():
        opcion = int(opcion)
        if opcion == 1:
            dia = elegir_dia()
            paciente = input("Ingrese nombre del paciente (solo letras): ")
            while not validar_nombre(paciente):
                paciente = input("Nombre inválido. Ingrese nombre del paciente (solo letras): ")
            if nombre_existe(dia, paciente):
                print("Nombre ya existe en ese día.")
            else:
                asignar_turno(dia, paciente)
        elif opcion == 2:
            dia = elegir_dia()
            paciente = input("Ingrese nombre del paciente a cancelar (solo letras): ")
            while not validar_nombre(paciente):
                paciente = input("Nombre inválido. Ingrese nombre del paciente a cancelar (solo letras): ")
            cancelar_turno(dia, paciente)
        elif opcion == 3:
            dia = elegir_dia()
            ver_agenda(dia)
        elif opcion == 4:
            resumen_general()
        elif opcion == 5:
            print("Sistema cerrado.")
            break
        else:
            print("Opción inválida.")
    else:
        print("Opción inválida.")