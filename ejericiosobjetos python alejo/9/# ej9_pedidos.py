# ej9_pedidos.py
from typing import List

class Producto:
    def __init__(self, nombre: str, codigo: str, precio_unitario: float):
        self.nombre = nombre
        self.codigo = codigo
        self.precio_unitario = precio_unitario

class ItemPedido:
    def __init__(self, producto: Producto, cantidad: int):
        self.producto = producto
        self.cantidad = cantidad

    def subtotal(self) -> float:
        return self.cantidad * self.producto.precio_unitario

class Pedido:
    def __init__(self, cliente: "Cliente", fecha: str):
        self.cliente = cliente  # asociación: Pedido pertenece a Cliente
        self.fecha = fecha
        self.items: List[ItemPedido] = []  # composición: items pertenecen al pedido

    def agregar_item(self, producto: Producto, cantidad: int):
        self.items.append(ItemPedido(producto, cantidad))

    def total(self) -> float:
        return sum(item.subtotal() for item in self.items)

class Cliente:
    def __init__(self, nombre: str, email: str, telefono: str):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.pedidos: List[Pedido] = []

    def crear_pedido(self, fecha: str) -> Pedido:
        pedido = Pedido(self, fecha)
        self.pedidos.append(pedido)
        return pedido

# Prueba rápida
if __name__ == "__main__":
    p1 = Producto("Camiseta", "P001", 20.0)
    p2 = Producto("Gorra", "P002", 10.0)
    cliente = Cliente("Sofía", "sofia@mail.com", "300111222")
    pedido = cliente.crear_pedido("2025-11-21")
    pedido.agregar_item(p1, 2)
    pedido.agregar_item(p2, 1)
    print("Total del pedido:", pedido.total())
