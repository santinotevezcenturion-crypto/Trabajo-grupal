def desarrolladora():
    """Función única que gestiona todo el sistema de la desarrolladora."""
    
    
    while True:
        # 1. Mostrar el menú principal
        print("DESARROLLADORA")
        print("====================================")
        print("USUARIO:    indiedev")
        print("TIPO:       desarrolladora")
        print("Estudio:    UTN Banking")
        print("====================================")
        print("1. Ver datos del estudio")
        print("2. Publicar juego (simulado)")
        print("3. Ver ventas (simulado)")
        print("4. Salir")
        print("====================================")
        
        opcion = input("Seleccione una opción (1-4): ")
    
        match opcion:
            case "1":
                nombre = "UTN Banking"
                pais = "Argentina"
                motor_grafico = "Unreal Engine"
                anios_de_la_empresa = "20"
                juegos_publicados = "300"
                empleados = "250"

                print("--- DATOS DEL ESTUDIO ---")
                print(f"Nombre del estudio: {nombre}")
                print (f"Pais:{pais} ")
                print (f"Motor grafico: {motor_grafico}")
                print (f"Años de la empresa: {anios_de_la_empresa}")
                print (f"Juegos publicados: {juegos_publicados}")
                print (f"Empleados totales: {empleados}")

                
            
            case "2":
                print("--- PUBLICAR JUEGO ---")
                nombre_juego = input("Ingrese el nombre del videojuego: ")
                
                
                while True:
                    try:
                        precio = float(input("Ingrese el precio del videojuego: "))
                        if precio > 0:
                            break
                        else:
                            print(" El precio debe ser mayor a 0.")
                    except ValueError:
                        print(" Ingrese un número válido.")

                print(f"El juego '{nombre_juego}' ha sido publicado a ${precio:.2f}")
            
            case "3":
                print("--- VER VENTAS (SIMULADO) ---")
                print("Ventas del mes: 120 copias vendidas.")
            
            case "4":
                print(" Saliendo del sistema de desarrolladora. ¡Hasta luego!")
                break  # Rompe el while y termina la función
            
            case _:
                print(" Opción inválida. Por favor, elija una opción del 1 al 4.")
        
        # Pausa antes de volver a mostrar el menú
        input("\nPresione Enter para continuar...")
