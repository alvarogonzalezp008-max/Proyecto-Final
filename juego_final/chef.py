import pyxel

from constantes import (
    SPRITE_CHEF1_ABAJO,
    SPRITE_CHEF1_ARRIBA,
    SPRITE_CHEF1_DER,
    SPRITE_CHEF1_IZQ,
    SPRITE_CHEF2_ABAJO,
    SPRITE_CHEF2_ARRIBA,
    SPRITE_CHEF2_DER,
    SPRITE_CHEF2_IZQ,
    VELOCIDAD_CHEF,
)


class Chef:
    def __init__(self, numero: int, x: int, y: int):
        self.numero = numero
        self.x = x
        self.y = y
        self.__sprites = self.__obtener_sprites_por_numero(numero)
        self.direccion = "abajo"
        self.__sprite = self.__sprites[self.__direccion]
        self.__objeto = None


    def __obtener_sprites_por_numero(self, numero: int)-> dict:
        if numero == 1:
            return{
            "abajo": SPRITE_CHEF1_ABAJO,
            "arriba" : SPRITE_CHEF1_ARRIBA,
            "izquierda" : SPRITE_CHEF1_IZQ,
            "derecha" : SPRITE_CHEF1_DER,
            }
        return {
            "abajo" : SPRITE_CHEF2_ABAJO,
            "arriba" : SPRITE_CHEF2_ARRIBA,
            "izquierda" : SPRITE_CHEF2_IZQ,
            "derecha" : SPRITE_CHEF2_DER
        }


    @property
    def numero(self)-> int:
        return self.__numero
    @numero.setter
    def numero(self, valor: int):
        if not isinstance(valor, int):
            raise TypeError("El numero debe ser un entero.")
        if valor not in (1, 2):
            raise ValueError("El numero del chef debe ser 1 o 2.")
        self.__numero = valor

    @property
    def x (self)-> int:
        return self.__x
    @x.setter
    def x(self, valor: int):
        if not isinstance(valor, int):
            raise TypeError("La x debe ser un numero entero.")
        if valor < 0:
            raise ValueError("La cordenada x no puede ser un numero negativo.")
        self.__x = valor

    @property
    def y (self)-> int:
        return self.__y
    @y.setter
    def y (self, valor: int):
        if not isinstance(valor, int):
            raise TypeError("La y debe ser un numero entero.")
        if valor < 0:
            raise ValueError("La cordenada y no puede ser un numero negativo.")
        self.__y = valor


    @property
    def direccion(self)-> str:
        return self.__direccion
    @direccion.setter
    def direccion(self, valor: str):
        if not isinstance(valor, str):
            raise TypeError("La sirecion debe ser una cadena de texto.")
        if valor not in ("arriba", "abajo", "derecha", "izquierda"):
            raise ValueError("Direccion no valida.")
        self.__direccion = valor

    @property
    def sprite(self)-> tuple:
        return self.__sprite
    @sprite.setter
    def sprite(self, valor: tuple):
        if not isinstance(valor, tuple):
            raise TypeError("El sprite debe ser una tupla.")
        if len(valor) != 5:
            raise ValueError("El sprite debe tener 5 valores.")
        self.__sprite = valor

    @property
    def objeto(self):
        return self.__objeto

    @objeto.setter
    def objeto(self, valor):
        self.__objeto = valor

    def dibujar(self):
        pyxel.blt(self.__x, self.__y, *self.__sprite, 0)


    def mover(self, direccion: str, puede_avanzar: bool = True):
        self.direccion = direccion
        self.sprite = self.__sprites[self.__direccion]
        if puede_avanzar:
            if self.__direccion == "arriba":
                self.y -= VELOCIDAD_CHEF
            elif self.__direccion == "abajo":
                self.y += VELOCIDAD_CHEF
            elif self.__direccion == "izquierda":
                self.x -= VELOCIDAD_CHEF
            elif self.__direccion == "derecha":
                self.x += VELOCIDAD_CHEF
         
        
        
        
        
        
        
        
        
        
        """Actualiza la orientacion del chef y lo desplaza si no hay obstaculo."""
        # 1. Guarda la nueva direccion usando la propiedad (self.direccion = ...)
        #    para que pase por tu setter y compruebe que es valida.

        # 2. Actualiza self.sprite buscando la nueva direccion en tu diccionario self.__sprites.

        # 3. Si puede_avanzar es True, suma o resta VELOCIDAD_CHEF a self.x o self.y
        #    segun si direccion es "arriba", "abajo", "izquierda" o "derecha".
        #    (Recuerda: en pantalla, subir resta en Y y bajar suma en Y).