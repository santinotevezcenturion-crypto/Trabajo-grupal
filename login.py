from jugador import *
from t import *
from admin import *



def login():
    print("         === Bienvenido a UbisoftHater ===")
    print("         --- La mejor plataforma de juegos ---")
    print("         $$$ Aca podes comprar, publicar, ver estadisticas y crear usuarios totalmente gratis $$$")

    while True:
        usuario = input("\033[91m" + "PARA INICIAR SESION NECESITA INGRESAR EL NOMBRE DE USUARIO: " + "\033[0m")
        contrasena = input("\033[92m" + "AHORA INGRESE SU CONTRASENIA: " + "\033[0m")

        if len(usuario) < 3:
            print("Error: el usuario debe tener al menos 3 caracteres.")
        elif len(contrasena) < 6:
            print("Error: la contraseña debe tener al menos 6 caracteres.")
        else:
            if usuario == "jugador1" and contrasena == "vegetta777":
                jugador()
            elif usuario == "rockstargames" and contrasena == "reddeadonline":
                desarrolladora()
            elif usuario == "adminsteam" and contrasena == "admin999":
                administrador()
            else:
                print("Usuario o contraseña incorrectos.")
