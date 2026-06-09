def jugador():
    
    while True:
        print("JUGADOR")
        print("====================================")
        print("USUARIO:    progamer01")
        print("TIPO:       Jugador")
        print("====================================")
        print("                                     ")
        print("1. Ver perfil")
        print("2. Explorar catalogo")
        print("3. Salir")
        print("                                     ")
        print("====================================")
        
        opcion = input("Seleccione una opción (1-3): ")
    
        match opcion:
            case "1":
                nombre = "Max Verstappen"
                usuario = "GoatStappen"
                mail = "maxverstappen33@gmail.com"
                fav = "iRacing"

                horas = 153
                experiencia = 7382
                juegos = 33

                print(f"Nombre:  {nombre}")
                print(f"Usuario:  {usuario}")
                print(f"MAIL:  {mail}")
                print(f"Juego favorito:  {fav}")
                print(f"Horas jugadas:  {horas}")
                print(f"Experiencia:  {experiencia}")
                print(f"Juegos en biblioteca:  {juegos}")
            
            case "2":
                empresa = input("Ingrese nombre de empresa desarrolladora: ")
                
                if len(empresa) < 4:
                    print("El nombre debe tener al menos 4 caracteres.")
                else:
                    print(f"Juegos de {empresa}:")
                    print("1. iRacing            - $29.99")
                    print("2. Forza Horizon 6    - $59.99")
                    print("3. Gran Turismo 7     - $49.99")

                    opcion_juego = input("Elija un juego (1-3): ")

                    match opcion_juego:         #match case adentto del case 2
                        case "1":
                            juego = "iRacing"
                            precio = 29.99
                        case "2":
                            juego = "Forza Horizon 6"
                            precio = 59.99
                        case "3":
                            juego = "Gran Turismo 7"
                            precio = 49.99
                        case _:
                            print("Opción inválida.")
                            juego = None

                    if juego:                    #solo continua si eligio un juego valido
                        print("Métodos de pago:")
                        print("1. Tarjeta de Crédito")
                        print("2. Tarjeta de Débito")
                        print("0. Ninguno (cancelar)")

                        opcion_pago = input("Elija un método (0-2): ")

                        match opcion_pago:       
                            case "0":
                                print("Operación cancelada.")
                            case "1":
                                print(f"Compra confirmada: {juego} con Tarjeta de Crédito.")
                                print(f"Total: ${precio}")
                            case "2":
                                print(f"Compra confirmada: {juego} con Tarjeta de Débito.")
                                print(f"Total: ${precio}")
                            case _:
                                print("Opción inválida.")

            case "3":
                print("Saliendo del sistema del Jugador")
                break  
            
            case _:
                print("Opción inválida. Por favor, elija una opción del 1 al 3.")
        
        input("\nPresione Enter para continuar...")




