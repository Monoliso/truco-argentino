# os module is for systemcall
from __future__ import annotations
from enum import Enum, IntEnum
from functools import reduce
import sys

if sys.version_info[0:2] != (3, 8):
    raise Exception("Requiere Python 3.8")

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

# Palo = Enum(
#     "Palo", ["Espada", "Basto", "Oro", "Copa"]
# )

class Carta:
    def __init__(self, valor: Valor, palo: Palo):
        self.valor: Valor = valor
        self.palo: Palo = palo

    def __eq__(self, otra_carta: Carta) -> bool:
        return self.valor == otra_carta.valor and self.palo == otra_carta.palo

    def __str__(self) -> str:
        return f"{self.valor.name} de {self.palo.name}"
    
    def __repr__(self) -> str:
        return f"({self.valor.name}, {self.palo.name})"
    
    # 1, ..., 12
    # Copa, Basto, Oro, Espada
    # 4, 5, 6, 7*, 10, 11, 12, 1*, 2, 3 #-# 7*, 1*

    # def __gt__(self, otra_carta: Carta) -> bool:

    # def __gt__(self, otra_carta) -> bool:
    #     ancho_espada: bool = otra_carta.valor == 1 and otra_carta.palo == Palo.Espada
    #     siete_espada: bool = otra_carta.valor == 7 and otra_carta.palo == Palo.Espada

    #     if self.valor == Valor.Uno:
    #         if self.palo == Palo.Espada: return True
    #         if self.palo == Palo.Basto and not ancho_espada: return True
        
    #     if self.valor == Valor.Siete:
    #         if self.palo == Palo.Espada: return True
    #         if self.palo == Palo.Oro and not siete_espada: return True
    #     return self.valor > otra_carta.valor

def carta_comp(self: Carta, otra_carta: Carta) -> bool:
        
    excepciones: tuple = (
        Carta(Valor.Uno, Palo.Espada),
        Carta(Valor.Uno, Palo.Basto),
        Carta(Valor.Siete, Palo.Espada),
        Carta(Valor.Siete, Palo.Oro)
    )

    if self in excepciones and otra_carta in excepciones:
        return excepciones.index(otra_carta) > excepciones.index(self)
    if self in excepciones: return True
    if otra_carta in excepciones: return False
    if self.valor == otra_carta.valor:
        return True
    return self.valor > otra_carta.valor

def carta_max(self: Carta, otra_carta: Carta) -> Carta:
        
    excepciones: tuple = (
        Carta(Valor.Siete, Palo.Oro),
        Carta(Valor.Siete, Palo.Espada),
        Carta(Valor.Uno, Palo.Basto),
        Carta(Valor.Uno, Palo.Espada)
    )

    if self in excepciones and otra_carta in excepciones:
        return self if excepciones.index(self) > excepciones.index(otra_carta)\
            else otra_carta
    if self in excepciones: return self
    if otra_carta in excepciones: return otra_carta
    if self.valor == otra_carta.valor:
        return self
    return self if self.valor > otra_carta.valor else otra_carta

def carta_ganadora(mesa: list[Carta]) -> Carta:
    return reduce(carta_max, mesa, mesa[0])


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
