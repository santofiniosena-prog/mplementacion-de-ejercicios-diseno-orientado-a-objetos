# ej10_zoologico.py
from abc import ABC, abstractmethod
from typing import List

class Animal(ABC):
    def __init__(self, nombre: str, edad: int, especie: str):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie

    @abstractmethod
    def hacer_sonido(self):
        pass

    @abstractmethod
    def comer(self):
        pass

class Mamifero(Animal):
    def __init__(self, nombre, edad, especie, tipo_pelaje: str):
        super().__init__(nombre, edad, especie)
        self.tipo_pelaje = tipo_pelaje

    def amamantar(self):
        print(f"{self.nombre} está amamantando a sus crías.")

class Ave(Animal):
    def __init__(self, nombre, edad, especie, envergadura: float):
        super().__init__(nombre, edad, especie)
        self.envergadura = envergadura

    def volar(self):
        print(f"{self.nombre} está volando.")

# Implementaciones concretas
class Leon(Mamifero):
    def hacer_sonido(self):
        print("Ruge")

    def comer(self):
        print(f"{self.nombre} come carne.")

class Loro(Ave):
    def hacer_sonido(self):
        print("Habla/Imita sonidos")

    def comer(self):
        print(f"{self.nombre} come semillas/verduras.")

# Jaula y Cuidador
class Cuidador:
    def __init__(self, nombre: str, anos_experiencia: int):
        self.nombre = nombre
        self.anos_experiencia = anos_experiencia

class Jaula:
    def __init__(self, numero: int, capacidad: int, cuidador: Cuidador):
        self.numero = numero
        self.capacidad = capacidad
        self.cuidador = cuidador
        self.animales: List[Animal] = []

    def asignar_animal(self, animal: Animal):
        if len(self.animales) < self.capacidad:
            self.animales.append(animal)
        else:
            print("Jaula llena.")

    def listar_animales(self):
        for a in self.animales:
            print(f"{a.especie} - {a.nombre}")

# Prueba rápida
if __name__ == "__main__":
    cuidador = Cuidador("Juan", 10)
    jaula = Jaula(1, 2, cuidador)
    leon = Leon("Simba", 5, "Panthera leo", "Corto")
    loro = Loro("Paco", 2, "Amazona", 0.4)
    jaula.asignar_animal(leon)
    jaula.asignar_animal(loro)
    jaula.listar_animales()
    leon.hacer_sonido()
    loro.volar()
