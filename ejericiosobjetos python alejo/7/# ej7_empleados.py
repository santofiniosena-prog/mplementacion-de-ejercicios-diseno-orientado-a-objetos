
from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre: str, id_emp: str, salario_base: float):
        self.nombre = nombre
        self.id_emp = id_emp
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self) -> float:
        pass

    def __str__(self):
        return f"{self.id_emp} - {self.nombre}"


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, id_emp, salario_base):
        super().__init__(nombre, id_emp, salario_base)

    def calcular_salario(self) -> float:
        return self.salario_base


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, id_emp, tarifa_hora):
        super().__init__(nombre, id_emp, salario_base=0.0)
        self.tarifa_hora = tarifa_hora
        self.horas = 0

    def registrar_horas(self, horas: float):
        self.horas += horas

    def calcular_salario(self) -> float:
        return self.tarifa_hora * self.horas


# Prueba rápida
if __name__ == "__main__":
    e1 = EmpleadoTiempoCompleto("María", "EMP001", 1500.0)
    e2 = EmpleadoPorHoras("Jorge", "EMP002", 10.0)
    e2.registrar_horas(120)  # 120 horas trabajadas
    print(e1, "Salario:", e1.calcular_salario())
    print(e2, "Salario:", e2.calcular_salario())
