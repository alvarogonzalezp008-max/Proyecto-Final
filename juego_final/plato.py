import pyxel

from constantes import (
    BATIDORA,
    SARTEN,
    SPRITE_GAZPACHO,
    SPRITE_HUEVOS_ROTOS,
    SPRITE_PLATO_SUCIO,
    SPRITE_PLATO_VACIO,
    SPRITE_TORTILLA,
)
from ingredientes import (
    CEBOLLA,
    CHORIZO,
    HUEVO,
    Ingrediente,
    PATATA,
    TOMATE,
)

GAZPACHO = "gazpacho"
TORTILLA = "tortilla"
HUEVOS_ROTOS = "huevos_rotos"
MEZCLA_FALLIDA = "fallido"

PREPARACIONES_VALIDAS = (GAZPACHO, TORTILLA, HUEVOS_ROTOS, MEZCLA_FALLIDA)


class Plato:
    def __init__(self):
        self.__ingredientes = []
        self.__preparacion = None
        self.__sprite = SPRITE_PLATO_VACIO

    def __actualizar_sprite(self):
        sprites_preparacion = {
            None: SPRITE_PLATO_VACIO,
            GAZPACHO: SPRITE_GAZPACHO,
            TORTILLA: SPRITE_TORTILLA,
            HUEVOS_ROTOS: SPRITE_HUEVOS_ROTOS,
            MEZCLA_FALLIDA: SPRITE_PLATO_SUCIO,
        }
        self.__sprite = sprites_preparacion[self.__preparacion]

    @property
    def ingredientes(self) -> list:
        return list(self.__ingredientes)

    @property
    def preparacion(self):
        return self.__preparacion

    @preparacion.setter
    def preparacion(self, valor):
        if valor is not None:
            if not isinstance(valor, str):
                raise TypeError("La preparacion debe ser una cadena de texto o None.")
            if valor not in PREPARACIONES_VALIDAS:
                raise ValueError(f"Preparacion no valida: {valor}")
        self.__preparacion = valor
        if valor is not None:
            self.__ingredientes = []
        self.__actualizar_sprite()

    @property
    def esta_vacio(self) -> bool:
        return len(self.__ingredientes) == 0 and self.__preparacion is None

    @property
    def esta_lleno(self) -> bool:
        return not self.esta_vacio

    @property
    def sprite(self) -> tuple:
        return self.__sprite

    def anadir_ingrediente(self, ingrediente: Ingrediente) -> bool:
        if not isinstance(ingrediente, Ingrediente):
            raise TypeError("Solo se pueden anadir objetos de tipo Ingrediente.")
        if self.__preparacion is not None:
            return False
        self.__ingredientes.append(ingrediente)
        return True

    def vaciar(self):
        self.__ingredientes = []
        self.__preparacion = None
        self.__actualizar_sprite()

    def transferir_a(self, otro_plato: "Plato") -> bool:
        if not isinstance(otro_plato, Plato):
            raise TypeError("El destino debe ser un objeto de tipo Plato.")
        if self.esta_vacio or self.__preparacion is not None:
            return False
        if otro_plato.preparacion is not None:
            return False

        for ingrediente in self.__ingredientes:
            otro_plato.anadir_ingrediente(ingrediente)
        self.vaciar()
        return True

    def dibujar(self, x: int, y: int):
        pyxel.blt(x, y, *self.__sprite, 0)
        if self.__preparacion is None and len(self.__ingredientes) > 0:
            self.__ingredientes[-1].dibujar(x, y)

    def validar_receta(self, aparato: str) -> str:
        nombres = []
        todo_cortado = True

        for ingrediente in self.__ingredientes:
            if ingrediente.necesita_corte:
                todo_cortado = False
            nombres.append(ingrediente.tipo)
        if not todo_cortado:
            return MEZCLA_FALLIDA

        nombres_ordenados = sorted(nombres)

        if aparato == BATIDORA and nombres_ordenados == sorted([TOMATE, CEBOLLA]):
            return GAZPACHO
        elif aparato == SARTEN and nombres_ordenados == sorted([PATATA, CEBOLLA, HUEVO]):
            return TORTILLA
        elif aparato == SARTEN and nombres_ordenados == sorted([PATATA, HUEVO, CHORIZO]):
            return HUEVOS_ROTOS
        return MEZCLA_FALLIDA