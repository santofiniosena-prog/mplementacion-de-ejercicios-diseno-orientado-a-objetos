# ej6_formas.py
from abc import ABC, abstractmethod
import math

class Forma(ABC):
    def __init__(self, color: str):
        self.color = color

    @abstractmethod
    def area(self) -> float:
        pass

    def mostrar_info(self):
        print(f"Forma de color {self.color}, área = {self.area():.2f}")


class Circulo(Forma):
    def __init__(self, color: str, radio: float):
        super().__init__(color)
        self.radio = radio

    def area(self) -> float:
        return math.pi * (self.radio ** 2)


class Rectangulo(Forma):
    def __init__(self, color: str, largo: float, ancho: float):
        super().__init__(color)
        self.largo = largo
        self.ancho = ancho

    def area(self) -> float:
        return self.largo * self.ancho


# Prueba rápida
if __name__ == "__main__":
    c = Circulo("rojo", 3)
    r = Rectangulo("azul", 4, 5)
    c.mostrar_info()
    r.mostrar_info()
