class Pedidos:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad

    def __str__(self):
        return f"Pedido: {self.nombre} - Cantidad: {self.cantidad}"