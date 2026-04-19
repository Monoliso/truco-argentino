from tipos import InteraccionUsuario

class InteraccionConsola(InteraccionUsuario):
    def mostrar_opciones_canto(self, opciones: list) -> None:
        pass

    def elegir_canto(self, cant_opciones: list) -> int:
        return 0


def obtener_entrada_valida(arg: list[str]) -> Optional[int]:
    try:
        num_jugadores = int(arg[1])
    except (ValueError, IndexError):
        print("Debe ingresar la cantidad de jugadores", file=sys.stderr)
        return None
    if num_jugadores != 2 and num_jugadores != 4 and num_jugadores != 6:
        print(num_jugadores)
        print("Debe ingresar 2, 4 o 6 jugadores", file=sys.stderr)
        return None
    return num_jugadores


def imprimir_opciones(grupo_1: Grupo) -> None:
    print(f"{grupo_1}, ¿Qué desea cantar?\n"
          f"\t 1 - Truco\n"
          f"\t 2 - Envido\n")


def obtener_juego_correcto(grupo: Grupo) -> int:
    
    imprimir_opciones(grupo)
    ingreso = input("Elección: ")
    try: decision = int(ingreso)
    except ValueError:
        input("Debe ingresar un número. Intente de nuevo.")
        return obtener_juego_correcto(grupo)
    
    if decision < 1 or decision > 2:
        input(f"Debe ingresar un número comprendido entre 1 y 2. Intente de nuevo.")
        return obtener_juego_correcto(grupo)
    return decision


def cantar(grupo_1: Grupo, grupo_2: Grupo, apuesta: Truco.Apuesta):
    ingreso = obtener_juego_correcto(grupo_1)
    match ingreso:
        case 1:
            return Truco.responder_truco(grupo_2, Truco.generar_apuesta(grupo_1))
        case 2:
            print("Jodete!")
        case _:
            print("xd")