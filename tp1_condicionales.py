# Actividad 1
edad = int(input("Ingresa tu edad: "))
if edad > 17:
    print("Sos mayor de edad")
else:
    print("Sos menor de edad")

# Actividad 2
nota = int(input("Ingresa tu nota: "))

if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

# Actividad 3
input_number = int(input("Ingresa un numero par: "))

if input_number % 2 != 0:
    print("Debes ingresar un numero par")
else:
    print(f"Ingresaste un numero par: {input_number}")

# Actividad 4
input_edad = int(input("Ingresa tu edad: "))

if input_edad < 12:
    print("Eres un niño/a")
elif input_edad >= 12 and input_edad < 18:
    print("Eres un adolescente")
elif input_edad >= 18 and input_edad < 30:
    print("Eres un adulto joven")
elif input_edad >= 30:
    print("Eres un adulto")

# Actividad 5
password = input("Ingresa una contraseña: ")

if len(password) >= 8 and len(password) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

# Actividad 6
consumo_kwh = int(input("Ingrese un consumo electrioco en kWh: "))

if consumo_kwh < 150:
    print("Consumo bajo")
elif consumo_kwh >= 150 and consumo_kwh <= 300:
    print("Consumo medio")
elif consumo_kwh > 300:
    print("Consumo alto")
    if consumo_kwh > 500:
        print("Considere medidas de ahorro energético")

# Actividad 7
frase = input("Ingresa una frase: ")

if frase[-1] in "aeiou":
    frase = frase + "!"

print(frase)

# Actividad 8
nombre = input("Ingrese su nombre: ")

print(f"Seleccione una opcion: \n 1. Si quiere su nombre en mayúsculas. Por ejemplo: {nombre.upper()}. \n 2. Si quiere su nombre en minúsculas. Por ejemplo: {nombre.lower()}. \n 3. Si quiere su nombre con la primera letra mayúscula. Por ejemplo: {nombre.title()}. ")

# Actividad 9
magnitud = int(input("Ingrese la magnitud del terremoto: "))

if magnitud < 3:
    print("Muy leve")
elif magnitud >= 3 and magnitud < 4:
    print("Leve")
elif magnitud >= 4 and magnitud < 5:
    print("Moderado")
elif magnitud >= 5 and magnitud < 6:
    print("Fuerte")
elif magnitud >= 6 and magnitud < 7:
    print("Muy Fuerte")
elif magnitud > 7:
    print("Extremo")

# Actividad 10
emisferio = input("Ingrese hemisferio ('norte' o 'sur'): ").lower()
dia = int(input("Ingrese el día: "))
mes = int(input("Ingrese el mes: "))

if emisferio == "norte":
    if (mes == 12 and dia >= 21) or (mes == 1) or (mes == 2) or (mes == 3 and dia <= 20):
        print("Invierno")
    elif (mes == 3 and dia >= 21) or (mes == 4) or (mes == 5) or (mes == 6 and dia <= 20):
        print("Primavera")
    elif (mes == 6 and dia >= 21) or (mes == 7) or (mes == 8) or (mes == 9 and dia <= 20):
        print("Verano")
    elif (mes == 9 and dia >= 21) or (mes == 10) or (mes == 11) or (mes == 12 and dia <= 20):
        print("Otoño")

elif emisferio == "sur":
    if (mes == 12 and dia >= 21) or (mes == 1) or (mes == 2) or (mes == 3 and dia <= 20):
        print("Verano")
    elif (mes == 3 and dia >= 21) or (mes == 4) or (mes == 5) or (mes == 6 and dia <= 20):
        print("Otoño")
    elif (mes == 6 and dia >= 21) or (mes == 7) or (mes == 8) or (mes == 9 and dia <= 20):
        print("Invierno")
    elif (mes == 9 and dia >= 21) or (mes == 10) or (mes == 11) or (mes == 12 and dia <= 20):
        print("Primavera")

else:
    print("Ingrese un hemisferio válido (norte o sur).")
