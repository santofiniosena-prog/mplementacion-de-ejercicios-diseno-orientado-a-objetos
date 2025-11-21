# ej8_vehiculos.py
from abc import ABC, abstractmethod

class Vehiculo(ABC):
    def __init__(self, marca: str, modelo: str, capacidad: int):
        self.marca = marca
        self.modelo = modelo
        self.capacidad = capacidad

    @abstractmethod
    def mover(self):
        pass

    def __str__(self):
        return f"{self.marca} {self.modelo} (capacidad {self.capacidad})"

# Terrestre
class Terrestre(Vehiculo):
    def __init__(self, marca, modelo, capacidad, ruedas: int):
        super().__init__(marca, modelo, capacity := capacidad)
        self.ruedas = ruedas

    def frenar(self):
        print("Frenando vehículo terrestre.")

    def mover(self):
        print("Conducir por carretera.")

# Acuatico
class Acuatico(Vehiculo):
    def __init__(self, marca, modelo, capacidad, tipo_propulsion: str):
        super().__init__(marca, modelo, capacidad)
        self.tipo_propulsion = tipo_propulsion

    def anclar(self):
        print("Anclando embarcación.")

    def mover(self):
        print("Navegar en el agua.")

# Prueba rápida
if __name__ == "__main__":
    car = Terrestre("Hyundai", "i10", 5, 4)
    barco = Acuatico("Yamaha", "Fisher", 10, "Motor")
    print(car)
    car.mover()
    car.frenar()
    print(barco)
    barco.mover()
    barco.anclar()
