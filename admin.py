def administrador():

    while True:

        print("===== ADMINISTRADOR =====")
        print("Usuario: adminplat")
        print("Tipo: Administrador")
        print("1. Crear usuario")
        print("2. Borrar usuario")
        print("3. Ver información del sistema")
        print("4. Salir")

        opcion = input("Ingrese una opción: ")

        match opcion:

            case "1":
                print("--- CREAR USUARIO ---")

                usuario = input("Ingrese un nombre de usuario: ")

                while len(usuario) < 3:
                    print("Error: el nombre debe tener al menos 3 caracteres.")
                    usuario = input("Ingrese un nombre de usuario: ")

                contraseña = input("Ingrese una contraseña: ")

                while len(contraseña) < 6:
                    print("Error: la contraseña debe tener al menos 6 caracteres.")
                    contraseña = input("Ingrese una contraseña: ")

                rol = input("Ingrese el rol (jugador/desarrollador): ").lower()

                while rol != "jugador" and rol != "desarrollador":
                    print("Error: rol inválido.")
                    rol = input("Ingrese el rol (jugador/desarrollador): ").lower()

                informacion = input("Ingrese información adicional: ")

                print("\n--- USUARIO CREADO CORRECTAMENTE ---")
                print(f"Nombre de usuario: {usuario}")
                print(f"Rol: {rol}")
                print(f"Información adicional: {informacion}")

            case "2":
                print("--- BORRAR USUARIO ---")

                usuario = input("Ingrese el nombre de usuario a borrar: ")

                while len(usuario) < 3:
                    print("Error: el nombre debe tener al menos 3 caracteres.")
                    usuario = input("Ingrese el nombre de usuario a borrar: ")

                confirmar = input(f"¿Está seguro de borrar a '{usuario}'? (SI/NO): ").upper()

                if confirmar == "SI":
                    print("Usuario eliminado correctamente (simulación).")
                else:
                    print("Operación cancelada.")

            case "3":
                print("--- INFORMACIÓN DEL SISTEMA ---")

                print("Integrantes del grupo:")
                print(" Integrante 1: Santino Tevez Centurion")
                print(" Integrante 2: Tobias Ezequiel Nicolini")
                print(" Integrante 3: Santino Bautista Cazzuli")
                print(" Integrante 4: Benjamin Caceres")
                print(" Integrante 5:")
                print(" Integrante 6:")
                  

                print("Descripción:")
                print("Sistema de gestión de usuarios para una plataforma de videojuegos.")

                print("¿Para qué sirve?")
                print("Permite administrar usuarios y roles.")

                print("¿Qué problema resuelve?")
                print("Organiza la información de los usuarios del sistema.")

                print("Tipos de usuario:")
                print("- Jugador")
                print("- Desarrollador")
                print("- Administrador")

                print("Funcionalidades extra")

                print("Jugador:")
                print("- Ver perfil")
                print("- Consultar estadísticas")
                print("- Modificar datos personales")

                print("Desarrollador:")
                print("- Gestionar actualizaciones")
                print("- Ver reportes de errores")

                print("Administrador:")
                print("- Crear usuarios")
                print("- Eliminar usuarios")
                print("- Ver información del sistema")

            case "4":
                print("Saliendo del sistema...")
                break

            case _:
                print("Opción inválida.")