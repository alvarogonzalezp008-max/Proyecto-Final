"""Modulo que define la clase Tablero para gestionar la logica y el dibujado de Service Rush."""
import chef
import pyxel

from pedidos import ANCHO_COMANDA, LISTA_RECETAS, Pedido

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
    MAPA_COCINA,
    VELOCIDAD_CHEF,
    BASURA,
    BATIDORA,
    CAJON_CEBOLLA,
    CAJON_CHORIZO,
    CAJON_HUEVO,
    CAJON_PATATA,
    CAJON_TOMATE,
    ENCIMERA,
    ENTREGA,
    PASO,
    PLATOS,
    SARTEN,
    TABLA,
    
    )

from chef import Chef
from estacion import Estacion
from ingredientes import CEBOLLA, CHORIZO, HUEVO, Ingrediente, PATATA, TOMATE
from plato import Plato
class Tablero:
    """ Gestiona el motor Pyxel, el escenario, los dos chefs, los pedidos y el relor."""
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

    def __crear_estaciones(self) -> list:
        """Recorre MAPA_COCINA e instancia una Estacion por cada casilla fija."""
        estaciones = []
        for fila in range(FILAS):
            for columna in range(COLUMNAS):
                tipo= MAPA_COCINA[fila][columna]
                if tipo != SUELO:
                    estaciones.append(Estacion(fila, columna, tipo))
        return estaciones

    def iniciar(self):
        pyxel.run(self.update, self.draw)

    def update(self):
        self.__actualizar_movimiento()

    def draw(self):
        pyxel.cls(0)
        self.__dibujar_marcador()
        self.__dibujar_suelo()

        for estacion in self.__estaciones:
            estacion.dibujar()
        self.__chef1.dibujar()
        self.__chef2.dibujar()


    def __dibujar_suelo(self):
        for fila in range(FILAS):
            for columna in range(COLUMNAS):
                x = columna * TAMANO_CASILLA
                y = ALTO_MARCADOR + fila * TAMANO_CASILLA
                if (fila + columna) % 2 == 0:
                    sprite = SPRITE_SUELO_1
                else:
                    sprite = SPRITE_SUELO_2
                pyxel.blt(x, y, *sprite)

    def __dibujar_marcador(self):
        pyxel.rect(0,0, ANCHO_PANTALLA, ALTO_MARCADOR, 1)
        segundos = self.__tiempo_restante // FPS
        minutos = segundos // 60
        resto_segundos = segundos % 60
        pyxel.text(4, 4, f"PTS:{self.__puntuacion}", 7)
        pyxel.text(4,14, f"FALLOS:{self.__fallos}", 8)
        pyxel.text(4,24, f"{minutos:02d}:{resto_segundos:02d}", 10)

    def __actualizar_movimiento(self):
        """Lee el teclado para ambos chefs y gestiona sus movimientos"""
        direccion1 = None
        if pyxel.btn(pyxel.KEY_W):
            direccion1 = "arriba"
        elif pyxel.btn(pyxel.KEY_S):
            direccion1 = "abajo"
        elif pyxel.btn(pyxel.KEY_A):
            direccion1 = "izquierda"
        elif pyxel.btn(pyxel.KEY_D):
            direccion1 = "derecha"

        if direccion1 is not None:
            puede1 = self.__puede_moverse(self.__chef1, direccion1)
            self.__chef1.mover(direccion1, puede1)

        direccion2 = None

        if pyxel.btn(pyxel.KEY_UP):
            direccion2 = "arriba"
        elif pyxel.btn(pyxel.KEY_DOWN):
            direccion2 = "abajo"
        elif pyxel.btn(pyxel.KEY_LEFT):
            direccion2 = "izquierda"
        elif pyxel.btn(pyxel.KEY_RIGHT):
            direccion2 = "derecha"

        if direccion2 is not None:
            puede2 = self.__puede_moverse(self.__chef2, direccion2)
            self.__chef2.mover(direccion2, puede2)


    def __puede_moverse(self, chef, direccion: str)-> bool:
        """Comprueba que el chef puede avanzar en cualquier direccion sin chocar"""
        desplazamientos = {
            "arriba" : (0, -1),
            "abajo" : (0, 1),
            "izquierda" : (-1, 0),
            "derecha" : (1, 0),
        }

        dx = desplazamientos[direccion][0]
        dy = desplazamientos[direccion][1]
        nueva_x = chef.x + dx * VELOCIDAD_CHEF
        nueva_y = chef.y + dy * VELOCIDAD_CHEF

        if (nueva_x < 0 or nueva_x > ANCHO_PANTALLA - TAMANO_CASILLA or nueva_y < ALTO_MARCADOR or nueva_y > ALTO_PANTALLA - TAMANO_CASILLA):
            return False

        esquinas = [
            (nueva_x, nueva_y),
            (nueva_x + TAMANO_CASILLA - 1, nueva_y),
            (nueva_x, nueva_y + TAMANO_CASILLA - 1),
            (nueva_x + TAMANO_CASILLA - 1, nueva_y + TAMANO_CASILLA - 1)

        ]

        for cx, cy in esquinas:
            fila = (cy - ALTO_MARCADOR) // TAMANO_CASILLA
            columna = cx // TAMANO_CASILLA
            if MAPA_COCINA[fila][columna] != SUELO:
                return False
        return True

    def __dibujar_marcador(self):
        pyxel.rect(0, 0, ANCHO_PANTALLA, ALTO_MARCADOR, 1)
        segundos = self.__tiempo_restante // FPS
        minutos = segundos // 60
        resto_segundos = segundos % 60
        pyxel.text(4, 4, f"PTS:{self.__puntuacion}", 7)
        pyxel.text(4, 14, f"FALLOS:{self.__fallos}", 8)
        pyxel.text(4, 24, f"{minutos:02d}:{resto_segundos:02d}", 10)

        x_comanda = 64
        for pedido in self.__pedidos:
            pedido.dibujar(x_comanda, 4)
            x_comanda += ANCHO_COMANDA + 4

    def __buscar_estacion(self, fila: int, columna: int):
        for estacion in self.__estaciones:
            if estacion.fila == fila and estacion.columna == columna:
                return estacion
        return None

    def update(self):
        self.__actualizar_movimiento()
        self.__actualizar_acciones()

    def __actualizar_acciones(self):
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.__interactuar(self.__chef1)

        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.__interactuar(self.__chef2)

    def __interactuar(self, chef: Chef):
        """Gestiona la accion del chef sobre la estacion que tiene delante."""
        fila, columna = chef.___()
        estacion = self.__buscar_estacion(fila, columna)

        # Si mira al suelo o fuera del mapa, no hace nada
        if estacion is None:
            return

        cajones = {
            CAJON_CEBOLLA: CEBOLLA,
            CAJON_HUEVO: HUEVO,
            CAJON_CHORIZO: CHORIZO,
            CAJON_TOMATE: TOMATE,
            CAJON_PATATA: PATATA,
        }

        def __interactuar(self, chef: Chef):
            fila, columna = chef.obtener_casilla_frontal()
            estacion = self.__buscar_estacion(fila, columna)

            # Si mira al suelo o fuera del mapa, no hace nada
            if estacion is None:
             return

            cajones = {
                CAJON_CEBOLLA: CEBOLLA,
                CAJON_HUEVO: HUEVO,
                CAJON_CHORIZO: CHORIZO,
                CAJON_TOMATE: TOMATE,
                CAJON_PATATA: PATATA,
            }

            # 1. Cajones de ingredientes
            if estacion.tipo in cajones:
                ingrediente = Ingrediente(cajones[estacion.tipo])
                if chef.objeto is None:
                    chef.objeto = ingrediente
                elif isinstance(chef.objeto, Plato) and chef.objeto.preparacion is None:
                    chef.objeto.agregar_ingrediente(ingrediente)

             # 2. Pila de platos
            elif estacion.tipo == PLATOS:
                if chef.objeto is None:
                    chef.objeto = Plato()

            # 3. Basura
            elif estacion.tipo == BASURA:
                if isinstance(chef.objeto, Plato):
                    chef.objeto.vaciar()
                elif chef.objeto is not None:
                    chef.objeto = None

             # 4. Encimera y Paso (funcionan igual: dejar, coger o echar ingrediente al plato)
            elif estacion.tipo in (ENCIMERA, PASO):
                if chef.objeto is not None and estacion.objeto is None:
                    estacion.objeto = chef.objeto
                    chef.objeto = None
                elif chef.objeto is None and estacion.objeto is not None:
                    chef.objeto = estacion.objeto
                    estacion.objeto = None
                elif isinstance(estacion.objeto, Plato) and isinstance(chef.objeto, Ingrediente):
                    if estacion.objeto.preparacion is None:
                        estacion.objeto.agregar_ingrediente(chef.objeto)
                        chef.objeto = None

            # 5. Tabla, Batidora y Sarten (usan tus metodos del Sprint 3)
            elif estacion.tipo in (TABLA, BATIDORA, SARTEN):
                if isinstance(chef.objeto, Plato):
                    if chef.objeto.vacio:
                        estacion.recoger_en_plato(chef.objeto)
                    else:
                        estacion.procesar_plato(chef.objeto)

             # 6. Ventanilla de entrega
            elif estacion.tipo == ENTREGA:
                self.__entregar_plato(chef)

        def __entregar_plato(self, chef: Chef):
            if not isinstance(chef.objeto, Plato) or chef.objeto.preparacion is None:
                return

            # Buscamos en self.__pedidos si alguno coincide con el plato (sin usar break)
            entregado = False
            i = 0
            while i < len(self.__pedidos) and not entregado:
                pedido = self.__pedidos[i]
                if pedido.coincide_con(chef.objeto):
                    self.__puntuacion += pedido.puntos
                    self.__pedidos.pop(i)
                    entregado = True
                i += 1

            # Si el plato estaba fallido o nadie lo habia pedido, cuenta como fallo
            if not entregado:
                self.__fallos += 1

            # El plato se entrega y el chef vuelve a tener las manos libres
            chef.objeto = None
