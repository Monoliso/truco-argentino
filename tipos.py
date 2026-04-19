from abc import ABC, abstractmethod
from typing import Optional
from dataclasses import dataclass
from enum import Enum, IntEnum

type Jugador = str # Instancia de InteraccionUsuario 
# type Grupo = list[Jugador]

class Grupo:
    jugadores: list[Jugador]
    nombre: str

    def __init__(self, jugadores: list[Jugador], nombre: str):
        if not jugadores: raise IndexError("Empty list")
        if len(jugadores) > 3: raise Exception("More than 3 players")
        self.jugadores = jugadores
        self.nombre = nombre
    
    def establecer_nuevo_orden(self) -> None:
        anterior_primer_jugador = self.jugadores[0]
        self.jugadores = self.jugadores[1:] + [anterior_primer_jugador]

class Valor(IntEnum):
    Cuatro = 1
    Cinco = 2
    Seis = 3
    Siete = 4
    Diez = 5
    Once = 6
    Doce = 7
    Uno = 8
    Dos = 9
    Tres = 10

class Palo(Enum):
    Espada = 1
    Basto = 2
    Oro = 3
    Copa = 4

@dataclass
class Carta:
    valor: Valor
    palo: Palo

@dataclass
class Apuesta:
    grupo: Grupo
    puntaje: int
    aceptado: bool

@dataclass
class EstadoApuestas:
    truco: Optional[Apuesta] = None # En realidad debería ser una instancia de apuesta con otro constructor
    envido: Optional[Apuesta] = None

@dataclass
class EstadoMano:
    puntajes: dict[str,int]
    estado_apuestas: EstadoApuestas
    resultados_ronda: list[Optional[Grupo]] = list()


class InteraccionUsuario(ABC):

    @abstractmethod
    def mostrar_opciones_canto(self, opciones: list) -> None:
        raise NotImplementedError

    @abstractmethod
    def elegir_canto(self, opciones: list) -> int:
        raise NotImplementedError