import pyxel

from constantes import (
    SPRITE_CEBOLLA_CORTADA,
    SPRITE_CEBOLLA,
    SPRITE_CHORIZO,
    SPRITE_CHORIZO_CORTADO,
    SPRITE_HUEVO,
    SPRITE_PATATA,
    SPRITE_PATATA_CORTADA,
    SPRITE_TOMATE,
    SPRITE_TOMATE_CORTADO,
)

TOMATE = "tomate"
PATATA = "patata"
CEBOLLA = "cebolla"
HUEVO = "huevo"
CHORIZO = "chorizo"

INGREDIENTES_VALIDOS = (TOMATE, PATATA, CEBOLLA, HUEVO, CHORIZO)
INGREDIENTES_CORTABLES = (TOMATE, PATATA, CEBOLLA, CHORIZO)


class Ingrediente:
    def __init__(self, tipo: str, cortado: bool = False):
        self.tipo = tipo
        self.cortado = cortado
        self.__sprite = self.__obtener_sprite()

    def __obtener_sprite(self) -> tuple:
        sprites_crudos = {
            TOMATE: SPRITE_TOMATE,
            PATATA: SPRITE_PATATA,
            CEBOLLA: SPRITE_CEBOLLA,
            HUEVO: SPRITE_HUEVO,
            CHORIZO: SPRITE_CHORIZO,
        }
        sprites_cortados = {
            TOMATE: SPRITE_TOMATE_CORTADO,
            PATATA: SPRITE_PATATA_CORTADA,
            CEBOLLA: SPRITE_CEBOLLA_CORTADA,
            CHORIZO: SPRITE_CHORIZO_CORTADO,
        }
        if self.__cortado and self.__tipo in sprites_cortados:
            return sprites_cortados[self.__tipo]
        return sprites_crudos[self.__tipo]

    @property
    def tipo(self) -> str:
        return self.__tipo

    @tipo.setter
    def tipo(self, valor: str):
        if not isinstance(valor, str):
            raise TypeError("El tipo de ingrediente debe ser una cadena de texto.")
        if valor not in INGREDIENTES_VALIDOS:
            raise ValueError(f"Ingrediente no valido: {valor}")
        self.__tipo = valor

    @property
    def cortado(self) -> bool:
        return self.__cortado

    @cortado.setter
    def cortado(self, valor: bool):
        if not isinstance(valor, bool):
            raise TypeError("El estado cortado debe ser un booleano.")
        if valor and self.__tipo not in INGREDIENTES_CORTABLES:
            raise ValueError(f"El ingrediente {self.__tipo} no se puede cortar.")
        self.__cortado = valor
        if hasattr(self, "_Ingrediente__tipo"):
            self.__sprite = self.__obtener_sprite()

    @property
    def necesita_corte(self) -> bool:
        return self.__tipo in INGREDIENTES_CORTABLES and not self.__cortado

    @property
    def sprite(self) -> tuple:
        return self.__sprite

    def cortar(self) -> bool:
        if self.necesita_corte:
            self.cortado = True
            return True
        return False

    def dibujar(self, x: int, y: int):
        pyxel.blt(x, y, *self.__sprite, 0)

    def __eq__(self, otro) -> bool:
        if not isinstance(otro, Ingrediente):
            return False
        return self.__tipo == otro.tipo and self.__cortado == otro.cortado