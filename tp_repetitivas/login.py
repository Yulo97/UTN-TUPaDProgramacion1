# Ejercicio 2 — “Acceso al Campus y Menú Seguro”
db_user = "alumno"
db_password = "python123"

login = False;

intentos_login = 1

while(intentos_login < 4):
    print(f"Intento {intentos_login}/3")
    
    user = input("Ingrese el usuario: ")
    password = input("Ingrese la contraseña: ")

    if(db_user == user and db_password == password):
        print("Acceso concedido.")
        intentos_login = 1
        login = True
        break

    print("Error: credenciales invalidas.")
    intentos_login += 1

if(login):
    while True:
        print("1. Estado  |  2. Cambiar clave  |  3. Mensaje  |  4. Salir")

        item_menu = input("Menu seleccionado: ")

        if(not item_menu.isdigit()):
            print("Error: ingrese un numero valido")
        elif(item_menu not in ["1", "2", "3", "4"]):
            print("Error: opcion fuera de rango.")
        else:
            if item_menu == "1":
                print("Inscripto.")
            elif item_menu == "2":
                nueva_clave = input("Ingresa la nueva password: ")
                nueva_clave_2 = input("Repite la password: ")

                if(nueva_clave == nueva_clave_2):
                    print("Contraseña cambiada.")
                else:
                    print("Las contraseñas deben coincidir.")

            elif item_menu == "3":
                print("Que tengas un excelente dia!")
            elif item_menu == "4":
                print("Logout realizado.")
                break
            else:
                print("Opción inválida")