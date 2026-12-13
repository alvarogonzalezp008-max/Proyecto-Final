import pyxel

from constantes import(FPS,
    PENALIZACION_GAZPACHO,
    PENALIZACION_HUEVOS_ROTOS,
    PENALIZACION_TORTILLA,
    PUNTOS_GAZPACHO,
    PUNTOS_HUEVOS_ROTOS,
    PUNTOS_TORTILLA,
    SPRITE_GAZPACHO,
    SPRITE_HUEVOS_ROTOS,
    SPRITE_TORTILLA,
    TAMANO_CASILLA,
    TIEMPO_GAZPACHO,
    TIEMPO_HUEVOS_ROTOS,
    TIEMPO_TORTILLA,
)

from ingredientes import CEBOLLA, CHORIZO, HUEVO, PATATA, TOMATE
from plato import GAZPACHO, HUEVOS_ROTOS, TORTILLA, Plato

RECETAS_DISPONIBLES = {
    GAZPACHO: {
        "ingredientes": [TOMATE, CEBOLLA],
        "tiempo": TIEMPO_GAZPACHO,
        "puntos": PUNTOS_GAZPACHO,
        "penalizacion": PENALIZACION_GAZPACHO,
        "sprite": SPRITE_GAZPACHO,
    },
    TORTILLA: {
        "ingredientes": [PATATA, CEBOLLA, HUEVO],
        "tiempo": TIEMPO_TORTILLA,
        "puntos": PUNTOS_TORTILLA,
        "penalizacion": PENALIZACION_TORTILLA,
        "sprite": SPRITE_TORTILLA,
    },
    HUEVOS_ROTOS: {
        "ingredientes": [PATATA, HUEVO, CHORIZO],
        "tiempo": TIEMPO_HUEVOS_ROTOS,
        "puntos": PUNTOS_HUEVOS_ROTOS,
        "penalizacion": PENALIZACION_HUEVOS_ROTOS,
        "sprite": SPRITE_HUEVOS_ROTOS,
    },
}

LISTA_RECETAS = (GAZPACHO, TORTILLA, HUEVOS_ROTOS)

ANCHO_COMANDA = 36
ALTO_BARRA_TIEMPO = 3
COLOR_FONDO_COMANDA = 1
COLOR_BARRA_OK = 11
COLOR_BARRA_ALERTA = 8
UMBRAL_ALERTA_TIEMPO = 0.25


class Pedido:
    def __init__(self, receta: str):
        self.receta = receta
        datos = RECETAS_DISPONIBLES[self.__receta]
        self.__ingredientes_necesarios = list(datos["ingredientes"])
        self.__puntos = datos["puntos"]
        self.__penalizacion = datos["penalizacion"]
        self.__sprite = datos["sprite"]
        self.__tiempo_total = datos["tiempo"] * FPS
        self.__tiempo_restante = self.__tiempo_total

    @property
    def receta(self) -> str:
        return self.__receta

    @receta.setter
    def receta(self, valor: str):
        if not isinstance(valor, str):
            raise TypeError("El nombre de la receta debe ser una cadena de texto.")
        if valor not in RECETAS_DISPONIBLES:
            raise ValueError(f"Receta desconocida: {valor}")
        self.__receta = valor

    @property
    def ingredientes_necesarios(self) -> list:
        return list(self.__ingredientes_necesarios)

    @property
    def puntos(self) -> int:
        return self.__puntos

    @property
    def penalizacion(self) -> int:
        return self.__penalizacion

    @property
    def tiempo_restante(self) -> int:
        return self.__tiempo_restante

    @property
    def segundos_restantes(self) -> int:
        return (self.__tiempo_restante + FPS - 1) // FPS

    @property
    def sprite(self) -> tuple:
        return self.__sprite

    def actualizar(self):
        if self.__tiempo_restante > 0:
            self.__tiempo_restante -= 1

    def ha_caducado(self) -> bool:
        return self.__tiempo_restante <= 0

    def coincide_con(self, plato: Plato) -> bool:
        if not isinstance(plato, Plato):
            raise TypeError("Se esperaba un objeto de tipo Plato.")
        return plato.preparacion == self.__receta

    def dibujar(self, x: int, y: int):
        pyxel.rect(x, y, ANCHO_COMANDA, TAMANO_CASILLA + ALTO_BARRA_TIEMPO + 4, COLOR_FONDO_COMANDA)
        pyxel.blt(x + 2, y + 2, *self.__sprite, 0)

        proporcion = self.__tiempo_restante / self.__tiempo_total
        ancho_max = ANCHO_COMANDA - 4
        ancho_actual = int(ancho_max * proporcion)
        color_barra = COLOR_BARRA_ALERTA if proporcion <= UMBRAL_ALERTA_TIEMPO else COLOR_BARRA_OK

        barra_y = y + TAMANO_CASILLA + 2
        pyxel.rect(x + 2, barra_y, ancho_actual, ALTO_BARRA_TIEMPO, color_barra)