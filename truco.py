
from enum import IntEnum, auto
from typing import Optional
# from main import Grupo

class EstadoTruco(IntEnum):
    Truco = auto()
    Retruco = auto()
    Vale_4 = auto()

# https://stackoverflow.com/questions/63318719/difference-between-type-alias-and-newtype
type Apuesta = tuple[Grupo, EstadoTruco]

def imprimir_opciones(grupo: Grupo, apuesta: Apuesta) -> None:

    print(f"{grupo}, ¿Cómo desea responder?\n"
          "\t 1 - Aceptar\n"
          "\t 2 - Rechazar")
    if puede_doblar_apuesta(grupo, apuesta):
        print(f"\t 3 - Quiero {EstadoTruco(apuesta[1].value + 1).name}\n")

def obtener_respuesta_valida(grupo: Grupo, apuesta: Apuesta) -> int:
    
    imprimir_opciones(grupo, apuesta)
    ingreso: str = input("Elección: ")
    try:
        decision = int(ingreso)
    except ValueError:
        input("Debe ingresar un número. Intente de nuevo.")
        return obtener_respuesta_valida(grupo, apuesta)
    
    valor_maximo: int = 3 if puede_doblar_apuesta(grupo, apuesta) else 2
    if decision < 1 or decision > valor_maximo:
        input(f"Debe ingresar un número comprendido entre 1 y {valor_maximo}. Intente de nuevo.")
        return obtener_respuesta_valida(grupo, apuesta)
    return decision

def responder_truco(grupo_responde: Grupo, apuesta: Apuesta) ->\
        tuple[Apuesta, bool]:
    
    decision: int = obtener_respuesta_valida(grupo_responde, apuesta)
    match decision:
        case 1: return (apuesta, True)
        case 2: return (apuesta, False)
        case 3:
            nueva_apuesta = doblar_apuesta(grupo_responde, apuesta)
            if not nueva_apuesta: return responder_truco(grupo_responde, apuesta)
            return responder_truco(apuesta[0], nueva_apuesta)
        case _:
            print("Entrada no válida! Repita el ingreso.")
            return responder_truco(grupo_responde, apuesta)

def generar_apuesta(grupo: Grupo) -> Apuesta:
    return (grupo, EstadoTruco.Truco)

def puede_doblar_apuesta(grupo: Grupo, apuesta: Apuesta) -> bool:
    if grupo == apuesta[0] or apuesta[1] == EstadoTruco.Vale_4: return False
    return True

def doblar_apuesta(grupo: Grupo, apuesta: Apuesta) -> Optional[Apuesta]:
    
    if not puede_doblar_apuesta(grupo, apuesta): return None
    # Si no hay una apuesta, se comienza una nueva.
    # if apuesta is None: return (grupo, EstadoTruco.Truco)
    return (grupo, EstadoTruco(apuesta[1].value + 1))