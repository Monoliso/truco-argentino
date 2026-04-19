#!/usr/bin/env python3.12

import sys
import socket
import json
import random
from typing import Optional

# Para sockets
# https://realpython.com/python-sockets/#tcp-sockets

# Para imprimir la dirección al arrancar 


def conectar_jugadores(acceso: socket.socket, num_jugadores: int):
    conexiones_jugadores = list()
    jugadores = dict()
    
    while True:
        conexion_jugador, direccion_jugador = acceso.accept()
        conexiones_jugadores.append(conexion_jugador)
        nombre_jugador = conexion_jugador.recv(1024).decode("utf-8")
        # Creo que podemos mantener la representación interna de los jugadores,
        # valiéndonos del diccionario, nunca mejor usado, para comunicarnos

        # jugadores[direccion_jugador] = nombre_jugador
        jugadores[nombre_jugador] = direccion_jugador
        conexion_jugador.send(f"{nombre_jugador}, entraste a la sala!".encode("utf-8"))
        if len(jugadores) == num_jugadores: break
    print(jugadores)
    return conexiones_jugadores, jugadores


def desconectar_jugadores(jugadores: list) -> None:
    jugador: socket.socket
    for jugador in jugadores:
        print(f"Se cerró la conexión con {jugador}")
        jugador.close()
    jugadores.clear()


def obtener_conexion(direccion: tuple, conexiones_jugadores: list):
    conexion: socket.socket
    jugador = conexiones_jugadores[0]
    for conexion in conexiones_jugadores:
        if conexion.getpeername() == direccion:
            jugador = conexion
    return jugador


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

def obtener_grupos(direccion_ip: str, puerto: int):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as acceso:
        acceso.bind((direccion_ip, puerto))
        acceso.listen()
        conexiones_jugadores, jugadores = conectar_jugadores(acceso, num_jugadores)
        orden_mano = list(jugadores.keys())
        random.shuffle(orden_mano)
        print(f"El orden de la mano: {orden_mano}")
        jugador_x = obtener_conexion(jugadores["Andres"], conexiones_jugadores)
        print(jugador_x)
        jugador_x.send(f"Hola Andrew".encode("utf-8"))
        desconectar_jugadores(conexiones_jugadores)
        acceso.close()
        print(jugadores)

def obtener_ganador_truco():
    pass

def comunicar_ganador():
    pass

def main(args: list[str]) -> int:
    PUERTO: int = 80
    # Hay que revisar esto
    DIRECCION_IP = socket.gethostbyname(socket.gethostname())

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as acceso:
        entrada_valida = obtener_entrada_valida(args)
        if not entrada_valida: return 1
        grupos = obtener_grupos(DIRECCION_IP, PUERTO)
        if not grupos: return 1
        grupo_ganador = obtener_ganador_truco(grupos)
        if not grupo_ganador: return 1
        comunicar_ganador(grupo_ganador)
    return 0

if __name__ == "__main__": exit(main(sys.argv))

# Conceptualmente los sockets son un tipo de dato que lleva la información para hacer las llamadas de sistemas.
# Dichos métodos pueden fallar, pero puedo actuar en consecuencia. Esos son los momentos peligrosos.