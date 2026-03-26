# Ejercicio 1
print("Hola Mundo!")

# Ejercicio 2
nombre = input("Por favor, ingresa tu nombre: ")
print(f"Hola {nombre}!")

# Ejercicio 3
nombre = input("Ingresa tu nombre: ")
apellido = input("Ingresa tu apellido: ")
edad = input("Ingresa tu edad: ")
pais = input("Ingresa tu pais: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {pais}")

# Ejercicio 4
import math

radio = float(input("Ingresa el radio del circulo: "))
area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio

print(f"El area del circulo es: {area}")
print(f"El perimetro del circulo es: {perimetro}")

# Ejercicio 5
segundos = int(input("Ingresa una cantidad de segundos: "))
horas = (segundos / 60 ) / 60

print(f"Tu cantidad de segundos equivalen a {horas} horas")

# Ejercicio 6
numero = int(input("Ingresa un numero: "))

for i in range(11):
    print(f"{numero} x {i} = {numero*i}")    

# Ejercicio 7
num1 = int(input(f"Ingresa el primer numero distinto a 0: "))
num2 = int(input(f"Ingresa el segundo numero distinto a 0: "))

if num1 == 0 or num2 == 0:
    print("No podes ingresar 0")
else:
    print(f"{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} * {num2} = {num1 * num2}")
    print(f"{num1} / {num2} = {num1 / num2}")

# Ejercicio 8
peso = float(input("Ingresa tu peso en kilos: "))
altura = float(input("Ingresa tu altura en metros: "))

imc = peso / altura ** 2
print(f"Tu IMC es: {imc}")

# Ejercicio 9
temperaturaC = float(input(f"Ingresa una temperatura en Celsius: "))
temperaturaF =  (9 / 5) * temperaturaC + 32
print(f"Le temperatura en Fahrenheit es: {temperaturaF}")

# Ejercicio 10
num1 = int(input(f"Ingresa el primer numero: "))
num2 = int(input(f"Ingresa el segundo numero: "))
num3 = int(input(f"Ingresa el tercer numero: "))

print(f"El promedio es {(num1 + num2 + num3) / 3}")





