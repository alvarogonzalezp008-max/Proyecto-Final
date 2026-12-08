import pyxel

from constantes import(
ANCHO_PANTALLA,
    ALTO_PANTALLA,
    ALTO_MARCADOR,
    TAMANO_CASILLA,
    COLUMNAS,
    FILAS,
    FPS,
    ESCALA_PANTALLA,
    TITULO_JUEGO,
    RUTA_RECURSOS,
    FILA_INICIAL_CHEF1,
    COL_INICIAL_CHEF1,
    FILA_INICIAL_CHEF2,
    COL_INICIAL_CHEF2,
    DURACION_SERVICIO,
    SUELO,
    SPRITE_SUELO_1,
    SPRITE_SUELO_2,
    MAPA_COCINA
)

from chef import Chef
from estacion import Estacion

class Tablero:
    def __init__(self):
        pyxel.init(
            ANCHO_PANTALLA,
            ALTO_PANTALLA,
            title=TITULO_JUEGO,
            fps=FPS,
            display_scale=ESCALA_PANTALLA,
        )    
        pyxel.load(RUTA_RECURSOS)

#creacion del escenario antes de empezar a jugar
        self.__estaciones= self.__crear_estaciones()

#personajes
        self.__chef1= Chef(
            1,
            COL_INICIAL_CHEF1 * TAMANO_CASILLA,
            ALTO_MARCADOR + FILA_INICIAL_CHEF1 * TAMANO_CASILLA,
        )

        self.__chef2= Chef(
            2,
            COL_INICIAL_CHEF2 * TAMANO_CASILLA,
            ALTO_MARCADOR + FILA_INICIAL_CHEF2 * TAMANO_CASILLA,
        )

#Estado inicial de la partida
        self.__puntuacion = 0
        self.__fallos = 0
        self.__tiempo_restante = DURACION_SERVICIO * FPS
        self.__pedidos = []

<<<<<<< HEAD
    
=======


        
        
>>>>>>> f98f3ddca2c32d91e38b71f169ea4c64d6f16d4e
