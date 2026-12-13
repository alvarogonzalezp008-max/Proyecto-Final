"""Modulo que define la clase Tablero para gestionar la logica y el dibujado de Service Rush."""
import chef
import pyxel
import random

from pedidos import Pedido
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
    PEDIDOS_NIVEL_INICIAL,
    RETARDO_PRIMER_PEDIDO,
    MAX_PEDIDOS_ACTIVOS,
    MAX_FALLOS,
    DURACION_SERVICIO,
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

        self.__nivel = 1
        self.__pedidos_totales = PEDIDOS_NIVEL_INICIAL
        self.__pedidos_generados = 0
        self.__espera_pedido = RETARDO_PRIMER_PEDIDO * FPS
        self.__game_over = False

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
        """Actualiza movimiento, acciones, pedidos y estado del servicio."""
        if self.__game_over:
            return
        self.__actualizar_movimiento()
        self.__actualizar_acciones()
        self.__actualizar_pedidos()
        self.__actualizar_partida()

    def __actualizar_pedidos(self):
        """Genera nuevos pedidos de forma uniforme y comprueba caducidades."""
        if len(self.__pedidos) < MAX_PEDIDOS_ACTIVOS and self.__pedidos_generados < self.__pedidos_totales:
            self.__espera_pedido -= 1
            if self.__espera_pedido <= 0:
                receta = random.choice(["gazpacho", "tortilla", "huevos_rotos"])
                self.__pedidos.append(Pedido(receta))
                self.__pedidos_generados += 1
                self.__espera_pedido = (DURACION_SERVICIO * FPS) // self.__pedidos_totales

            for pedido in list(self.__pedidos):
                pedido.actualizar()
                if pedido.ha_caducado():
                    self.__pedidos.remove(pedido)
                    self.__fallos += 1
                    self.__puntuacion = max(0, self.__puntuacion - pedido.penalizacion)

    def __actualizar_partida(self):
        """Controla el reloj del servicio, el fin por fallos y el cambio de nivel."""
        self.__tiempo_restante -= 1
        if self.__fallos >= MAX_FALLOS:
            self.__game_over = True
        elif self.__tiempo_restante <= 0:
            self.__nivel += 1
            self.__pedidos_totales += 1
            self.__pedidos= []
            self.__pedidos_generados = 0
            self.__espera_pedido = RETARDO_PRIMER_PEDIDO * FPS
            self.__tiempo_restante = DURACION_SERVICIO * FPS

    def draw(self):
        pyxel.cls(0)
        self.__dibujar_marcador()
        self.__dibujar_suelo()

        for estacion in self.__estaciones:
            estacion.dibujar()
        self.__chef1.dibujar()
        self.__chef2.dibujar()
        if self.__game_over:
            self.__dibujar_game_over()

    def __dibujar_game_over(self):
        pyxel.rect(36, 66, 120, 44, 0)
        pyxel.rectb(36, 66, 120, 44, 8)
        pyxel.text(78, 74, "GAME OVER", 8)
        pyxel.text(72, 86, f"PUNTOS: {self.__puntuacion}", 7)
        pyxel.text(78, 98, f"NIVEL: {self.__nivel}", 10)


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

        for i, pedido in enumerate(self.__pedidos):
            pedido.dibujar(54 + i * 45, 2)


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

    def __actualizar_acciones(self):
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.__procesar_accion(self.__chef1)
        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.__procesar_accion(self.__chef2)

    def __buscar_estacion(self, fila : int, columna : int):
        for estacion in self.__estaciones:
            if estacion.fila == fila and estacion.columna == columna:
                return estacion
        return None
    

    def __procesar_accion(self, chef):
        fila, columna = chef.obtener_casilla_frontal()
        estacion = self.__buscar_estacion(fila, columna)

        if estacion is None:
            return
        if chef.objeto is None:
            self.__accion_manos_vacias(chef, estacion)
        else:
            self.__accion_con_plato(chef, estacion)

    def __accion_manos_vacias(self, chef, estacion):
        if estacion.tipo == PLATOS and chef.numero == 2:
            chef.objeto = Plato()
        elif isinstance(estacion.objeto, Plato):
            chef.objeto = estacion.objeto
            estacion.objeto = None

    def __accion_con_plato(self, chef, estacion):
        """Gestiona la accion cuando el chef lleva un plato en las manos."""
        plato = chef.objeto
        cajones = {
            CAJON_CEBOLLA: "cebolla",
            CAJON_HUEVO: "huevo",
            CAJON_CHORIZO: "chorizo",
            CAJON_TOMATE: "tomate",
            CAJON_PATATA: "patata",
        }
        if estacion.tipo in cajones:
            plato.anadir_ingrediente(Ingrediente(cajones[estacion.tipo]))
        elif estacion.tipo in (TABLA, BATIDORA, SARTEN):  # noqa: SIM102
            if estacion.objeto is None and not plato.esta_vacio:
                estacion.procesar_plato(plato)
            elif estacion.objeto is not None and plato.esta_vacio and plato.preparacion is None:
                if estacion.tipo == TABLA:
                    for ingr in estacion.objeto:
                        plato.anadir_ingrediente(ingr)
                else:
                    plato.preparacion = estacion.objeto
                estacion.objeto = None
        elif estacion.tipo in (ENCIMERA, PASO):
            if estacion.objeto is None:
                estacion.objeto = plato
                chef.objeto = None
            elif isinstance(estacion.objeto, Plato) and not plato.esta_vacio:
                for ingr in plato.ingredientes:
                    estacion.objeto.anadir_ingrediente(ingr)
                plato.vaciar()
        elif estacion.tipo == BASURA:
            plato.vaciar()
        elif estacion.tipo == ENTREGA:  # noqa: SIM102
            if plato.preparacion is not None or not plato.esta_vacio:
                self.__entregar_plato(chef, plato)

    def __entregar_plato(self, chef, plato):
        """Valida si el plato entregado coincide con alguna comanda activa."""
        for pedido in self.__pedidos:
            if pedido.coincide_con(plato):
                self.__puntuacion += pedido.puntos
                self.__pedidos.remove(pedido)
                chef.objeto = None
                return
        self.__fallos += 1
        chef.objeto = None


        
    



