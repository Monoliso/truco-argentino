from enum import Enum, IntEnum, auto
from typing import NamedTuple
from functools import reduce

type Grupo = str
type Puntaje = int

class EstadoEnvido(IntEnum):
    Envido = 2
    Real_envido = 3
    Falta_envido = 4

    def __str__(self) -> str:
        return self.name.replace("_", " ")

class Envido(NamedTuple):
    apuesta: bool
    grupo: Grupo
    puntos: int

# Si se acepta, se puede empatar, y para empatar, hay que saber quién es mano.
# Si no se acepta, hay que saberlo también.

# Tal vez aceptarlo esté codificado en Envido.
def evaluar_envido(Grupo1, Grupo2, Envido) -> tuple[Grupo, Puntaje]:
    puntaje1: int = obtener_puntaje_envido(Grupo1, Envido)
    puntaje2: int = obtener_puntaje_envido(Grupo2, Envido)
    if puntaje1 == puntaje2: return (Grupo1, puntaje1)
    return (Grupo1, puntaje1) if puntaje1 > puntaje2 else (Grupo2, puntaje2)


def wrapper_env():
    g1: Grupo = "Mateo"
    g2: Grupo = "Luca"
    print(f"{g1}, qué quiere jugar?")
    print("\t 1 - Envido \t 2 - Real envido \t 3 - Falta envido")
    eleccion = int(input("Respuesta: "))
    # return responder_envido(g2, g1, [EstadoEnvido(eleccion+1)])
    return responder_envido2(g2, g1, [EstadoEnvido(eleccion+1)])


def responder_envido(g1, g2, traza: list[EstadoEnvido]) -> Envido:

    print(f"{g1}, cómo quiere responder?")
    cartel, cantidad = opciones_envido(traza)
    print(f"\t 1 - Acepto \t 2 - No acepto \t {cartel}")
    eleccion = obtener_respuesta_correcta(cantidad)
    if eleccion == 1: return Envido(apuesta=True, grupo=g1, puntos=sum(traza))
    if eleccion == 2: return Envido(apuesta=False, grupo=g2, puntos=1 if len(traza) == 1 
                                    else sum(traza[:-1]))
    return responder_envido(g2, g1, traza + [EstadoEnvido(eleccion - cantidad)])


def obtener_respuesta_correcta(cantidad) -> bool | EstadoEnvido:
    try: decision = int(input("Respuesta: "))
    except ValueError:
        input("Debe ingresar un número. Intente de nuevo.")
        return obtener_respuesta_correcta(cantidad)
    
    if decision < 0 or decision > (limite := cantidad + 2):
        input(f"Debe ingresar un número comprendido entre 1 y {limite}. Intente de nuevo.")
        return obtener_respuesta_correcta(cantidad)
    match decision:
        case 1: return True
        case 2: return False
    # 2, 3, 4
    # (3, 3) -> 2
    # (4, 3) -> 3
    # (5, 3) -> 4
    # (3, 2) -> 3
    # (4, 2) -> 4
    # (3, 1) -> 4


def opciones_envido(traza: list[EstadoEnvido]) -> tuple[str, int]:
    
    if not traza: return ("3 - Envido \t 4 - Real envido \t 5 - Falta envido", 3)
    if traza[-1] == EstadoEnvido.Falta_envido: return ("", 0)
    if traza[-1] == EstadoEnvido.Real_envido: return ("3 - Falta envido", 1)
    if traza[-1] == EstadoEnvido.Envido and len(traza) == 2:
        return ("3 - Real envido \t 4 - Falta envido", 2)
    return ("3 - Envido \t 4 - Real envido \t 5 - Falta envido", 3)

#############


def obtener_puntos(traza: list[EstadoEnvido], acepto: bool, diferencia: int) -> int:
    if not traza: return 0
    # Teniendo a los dos grupos se puede calcular la diferencia.
    if traza[-1] == EstadoEnvido.Falta_envido: return diferencia
    if not acepto and len(traza) == 1: return 1
    if not acepto: return sum(traza[:-1])
    return sum(traza)

def responder_envido2(g1, g2, traza: list[EstadoEnvido]) -> Envido:

    opciones = opciones_envido2(traza)
    print(f"{g1}, el equipo contrincante cantó {traza[-1]}, cómo quiere responder?")
    print("\t 1 - Acepto \n"
          "\t 2 - No acepto \n"
          f"{obtener_cartel_opciones(opciones)}")
    eleccion = obtener_respuesta_correcta2(opciones)
    if eleccion is True or eleccion is False:
	# avisar_contrincante(g2, eleccion)
        return Envido(apuesta=eleccion, grupo=g1, puntos=obtener_puntos(traza, eleccion, 5 - 2))
    return responder_envido2(g2, g1, traza + [eleccion])

def obtener_respuesta_correcta2(opciones: list[EstadoEnvido]) -> bool | EstadoEnvido:
    cantidad = len(opciones) + 2 # El 2 es para cubrir el boton de aceptar y rechazar. 
    try: decision = int(input("Respuesta: "))
    except ValueError:
        input("Debe ingresar un número. Intente de nuevo.")
        return obtener_respuesta_correcta2(opciones)
    
    if decision < 1 or decision > cantidad:
        input(f"Debe ingresar un número comprendido entre 1 y {cantidad}. Intente de nuevo.")
        return obtener_respuesta_correcta2(opciones)
    
    match decision:
        case 1: return True
        case 2: return False
        case _: return opciones[decision-3] # Desfase por si acepta o no.

# def obtener_respuesta_correcta2(cantidad: int) -> int:
#     try: decision = int(input("Respuesta: "))
#     except ValueError:
#         input("Debe ingresar un número. Intente de nuevo.")
#         return obtener_respuesta_correcta(cantidad)
    
#     if decision < 1 or decision > cantidad:
#         input(f"Debe ingresar un número comprendido entre 1 y {cantidad}. Intente de nuevo.")
#         return obtener_respuesta_correcta(cantidad)
#     return decision

def obtener_cartel_opciones(opciones: list[EstadoEnvido]) -> str:
    if not opciones: return str()
    formatear = lambda x: f"\t {x[0]} - {x[1]} \n" # Formatea tuplas
    concatenar = lambda x, y: x + y # Concatena listas
    return reduce(concatenar, map(formatear, enumerate(opciones, 3)))

def obtener_cartel_opciones2(opciones: list[EstadoEnvido]) -> str:
    """ Una forma más pytonica de hacerlo  """
    return str().join([f"{n} - {elemento} \t" for n, elemento in enumerate(opciones, 3)])

def opciones_envido2(traza: list[EstadoEnvido]) -> list[EstadoEnvido]:
    
    todas_las_opciones = [EstadoEnvido.Envido, EstadoEnvido.Real_envido, EstadoEnvido.Falta_envido]
    if not traza: return todas_las_opciones
    if traza[-1] == EstadoEnvido.Falta_envido: return []
    if traza[-1] == EstadoEnvido.Real_envido: return todas_las_opciones[2:]
    if traza[-1] == EstadoEnvido.Envido and len(traza) == 2: return todas_las_opciones[1:]
    return todas_las_opciones
