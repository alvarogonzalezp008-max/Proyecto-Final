"""Define las casillas fijas de la cocina"""

import pyxel

from plato import Plato

from constantes import (
    ALTO_MARCADOR,
    BASURA,
    BATIDORA,
    CAJON_CEBOLLA,
    CAJON_CHORIZO,
    CAJON_HUEVO,
    CAJON_PATATA,
    CAJON_TOMATE,
    COLUMNAS,
    ENCIMERA,
    ENTREGA,
    FILAS,
    PARED,
    PASO,
    PLATOS,
    SARTEN,
    SPRITE_BASURA,
    SPRITE_BATIDORA,
    SPRITE_CAJON,
    SPRITE_ENCIMERA,
    SPRITE_ENTREGA,
    SPRITE_PARED,
    SPRITE_PASO,
    SPRITE_PILA_PLATOS,
    SPRITE_SARTEN,
    SPRITE_TABLA,
    TABLA,
    TAMANO_CASILLA,
)


class Estacion:
    def __init__(self, fila: int, columna: int, tipo: str):
        self.fila = fila
        self.columna = columna
        self.tipo = tipo
        self.__sprite = self.__obtener_sprite_por_tipo(tipo)
        self.__objeto = None

    def __obtener_sprite_por_tipo(self, tipo: str)-> tuple:
        sprites_por_tipo={
            ENCIMERA: SPRITE_ENCIMERA,
            PARED: SPRITE_PARED,
            PASO: SPRITE_PASO,
            BASURA: SPRITE_BASURA,
            TABLA: SPRITE_TABLA,
            BATIDORA: SPRITE_BATIDORA,
            SARTEN : SPRITE_SARTEN,
            PLATOS: SPRITE_PILA_PLATOS,
            ENTREGA: SPRITE_ENTREGA,
            CAJON_CEBOLLA: SPRITE_CAJON,
            CAJON_HUEVO: SPRITE_CAJON,
            CAJON_CHORIZO: SPRITE_CAJON,
            CAJON_TOMATE: SPRITE_CAJON,
            CAJON_PATATA: SPRITE_CAJON
        }
        if tipo not in sprites_por_tipo:
            raise ValueError(f"Tipo de estacion no valido: {tipo}")
        return sprites_por_tipo[tipo]
    @property
    def fila(self)->int:
        return self.__fila
    @fila.setter
    def fila(self, valor: int):
        if not isinstance(valor, int):
            raise TypeError("La fila debe ser un numero entero.")
        if valor < 0 or valor >= FILAS:
            raise ValueError("La fila esta fuera de los limites de la cocina.")
        self.__fila = valor
    @property
    def columna(self)-> int:
        return self.__columna
    @columna.setter
    def columna(self, valor: int):
        if not isinstance(valor, int):
            raise TypeError("La columna debe ser un numero entero.")
        if valor < 0 or valor >= COLUMNAS:
            raise ValueError("La columna esta fuera de los limites de la cocina")
        self.__columna = valor

    @property
    def tipo(self)-> str:
        return self.__tipo 
    @tipo.setter
    def tipo(self, valor: str):
        if not isinstance(valor, str):
            raise TypeError("El tipo de estacion debe ser un texto")
        if valor.strip() == "":
            raise ValueError("El tipo de estacion no puede estar vacio")
        self.__tipo = valor

    @property
    def sprite(self)-> tuple:
        return self.__sprite
    @sprite.setter
    def sprite(self, valor: tuple):
        if not isinstance(valor, tuple):
            raise TypeError("El sprite debe ser una tupla.")
        if len(valor) != 5:
            raise ValueError("El sprite debe tener exactamente 5 valores")
        self.__sprite = valor

    @property
    def objeto(self):
        return self.__objeto
    @objeto.setter
    def objeto(self, valor):
        self.__objeto = valor

    def dibujar(self):
        x = self.__columna * TAMANO_CASILLA
        y = ALTO_MARCADOR + self.__fila * TAMANO_CASILLA
        pyxel.blt(x, y, *self.__sprite)
        if self.__objeto is not None:
            if isinstance(self.__objeto, list):
                for ingrediente in self.__objeto:
                    ingrediente.dibujar(x, y - 4)
            elif not isinstance(self.__objeto, str):
                self.__objeto.dibujar(x, y - 4)
    
    def procesar_plato(self, plato: Plato) -> bool:
        if not isinstance(plato, Plato):
            raise TypeError("Se esperaba un objeto de tipo Plato.")

        if self.objeto is not None or plato.esta_vacio or plato.preparacion is not None:
            return False

        if self.tipo == TABLA:
            ingredientes_tabla = plato.ingredientes
            for ingrediente in ingredientes_tabla:
                ingrediente.cortar()
            self.objeto = ingredientes_tabla
            plato.vaciar()
            return True

        if self.tipo in (BATIDORA, SARTEN):
            self.objeto = plato.validar_receta(self.tipo)
            plato.vaciar()
            return True

        return False

    def recoger_en_plato(self, plato: Plato) -> bool:
        if not isinstance(plato, Plato):
            raise TypeError("Se esperaba un objeto de tipo Plato.")

        if self.tipo not in (TABLA, BATIDORA, SARTEN):
            return False
        if self.objeto is None or not plato.esta_vacio:
            return False

        if self.tipo == TABLA:
            for ingrediente in self.objeto:
                plato.agregar_ingrediente(ingrediente)
        elif self.tipo in (BATIDORA, SARTEN):
            plato.agregar_preparacion(self.objeto)

        self.objeto = None
        return True