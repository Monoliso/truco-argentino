#!/usr/bin/env python3.12

from __future__ import annotations
from sys import version_info
from typing import Optional
from tipos import Grupo, Jugador, Carta, Valor, Palo, EstadoApuestas, EstadoMano
# import usuario

# import truco
# from Truco_temp import EstadoTruco, Apuesta
# from Envido import EstadoEnvido
# import Envido

if version_info[0:2] != (3, 12):
    raise Exception("Requiere Python 3.12")

# @dataclass
# class Grupo:
#     nombre: str

# def jugar_primera_ronda():

# def juego_truco(grupo_1, grupo_2) -> tuple[Grupo, int]

def cantar(jugador):
    jugador.mostrar_opciones_canto()
    jugador.elegir_canto()

def jugar_ronda(grupo_1: Grupo, grupo_2: Grupo, nro_ronda: int, partida) ->\
        tuple[EstadoApuestas, Optional[Jugador]]:

    mesa = list()
    ejemplo = ["Mateo", "Luca", "Santiago", "Teo"]
    g1 = ejemplo[::2]
    g2 = ejemplo[1::2]

    for jugador in ejemplo:
        jugador.mostrar_juego_canto()
        juega = jugador.obtener_si_juega() # Juega o canta
        if juega: mesa += [jugador.obtener_juego()]
        else:
            jugador.mostrar_posibles_cantos() # ??
            canto = obtener_canto(jugador, ejemplo)

    nueva_apuesta = EstadoApuestas()
    return (nueva_apuesta, None)


def jugar_mano(grupo_1: Grupo, grupo_2: Grupo, rondas: EstadoMano) -> dict[str, int]:
    
    # Dependen del resultado de las rondas
        # Casos de empate
        # Caso de ganar 2 rondas
    # Casos distintos de jugar ronda - Cómo mierda lo simbolizamos?
        # Caso de irse al mazo - Se devuelve un rechazo de truco de valor 2 en el caso que corresponda.
            # Además se considera como que todo el equipo se rinde, como el resto de jugadas.
        # Caso de rechazar truco

    # Acercamiento: bucle o recursión. Si utilizo recursión codifico el resultado de cada ronda en EstadoMano.


    resultado_rondas = [grupo_1, None]
    resultado_rondas1 = [None, None]
    resultado_rondas2 = [None, None, None]
    if len(resultado_rondas) >= 2 and not None in resultado_rondas:
        
    if not resultado_rondas: 

    return {grupo_1: 0}


def jugar_manos(grupo_1: Grupo, grupo_2: Grupo, puntaje_partida: dict[str, int]) -> Grupo:
    if puntaje_partida[grupo_1.nombre] >= 30: return grupo_1
    if puntaje_partida[grupo_2.nombre] >= 30: return grupo_2

    puntaje_mano = jugar_mano(grupo_1, grupo_2, EstadoMano(puntaje_partida, EstadoApuestas()))
    nuevo_puntaje_partida = {grupo:(puntaje_partida[grupo] + puntaje_mano[grupo])
                             for grupo in puntaje_partida.keys()}

    grupo_1.establecer_nuevo_orden()
    return jugar_manos(grupo_2, grupo_1, nuevo_puntaje_partida)

"""
    Nuestro programa es totalmente determinista. A partir de las jugadas (indistintamente de cuando se ingresen)
    el programa es capaz de obtener que grupo ganó la partida de Truco.


    Capas de abstracción:
    main: solicita los ganadores del juego y los muestra.
    -----
    jugar_manos: itera sobre los grupos aumentando en cada iteración el puntaje correspondiente.
    -----
    jugar_mano: audita que grupos ganaron las rondas y retorna el puntaje en la mano.
    -----
    jugar_ronda: obtiene la entrada de cada jugador y devuelve el ganador de la ronda.
    -----
    jugar_turno: solicita la entrada a la interfaz y devuelve la codificación adecuada.
"""

def main() -> None:
    # grupos = obtener_entrada_valida()

    # A través de la clase concreta se obtendrán los recursos de los jugadores.
    grupo_1 = Grupo(["Luca"], "xd")
    grupo_2 = Grupo(["Mateo"], "bomba")

    estado_inicial_partida = {grupo_1.nombre: 0, grupo_2.nombre: 0}
    ganador = jugar_manos(grupo_1, grupo_2, estado_inicial_partida)
    # ganador[0].mostrar_ganador(ganador)
    # mostrar_ganador(ganador)


# Mazo for Testing
AnchoEspada = Carta(Valor.Uno, Palo.Espada)
AnchoBasto = Carta(Valor.Uno, Palo.Basto)
AnchoOro = Carta(Valor.Uno, Palo.Oro)
AnchoCopa = Carta(Valor.Uno, Palo.Copa)

SieteEspada = Carta(Valor.Siete, Palo.Espada)
SieteBasto = Carta(Valor.Siete, Palo.Basto)
SieteCopa = Carta(Valor.Siete, Palo.Copa)

DiezOro = Carta(Valor.Diez, Palo.Oro)
DiezEspada = Carta(Valor.Diez, Palo.Espada)
DoceBasto = Carta(Valor.Doce, Palo.Basto)

tres_basto = Carta(Valor.Tres, Palo.Basto)

if __name__ == "__main__": main()


# list(itertools.chain.from_iterable(zip(grupo_1, grupo_2))
    # resultado_rondas = list()
    # for ronda in range(3):
    #     if ronda == 1: apuestas, ganador = jugar_ronda(grupo_1, grupo_2, ronda, partida)
    #     else: apuestas, ganador = jugar_ronda(grupo_1, grupo_2, ronda, partida)

    #     resultado_rondas += [ganador]
    #     if apuestas.truco and not apuestas.truco.aceptado: break