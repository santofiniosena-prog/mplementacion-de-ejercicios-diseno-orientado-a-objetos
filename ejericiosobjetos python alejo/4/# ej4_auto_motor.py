# ej4_auto_motor.py

class Motor:
    def __init__(self, cilindrada: float, tipo_combustible: str, potencia: int):
        self.cilindrada = cilindrada
        self.tipo_combustible = tipo_combustible
        self.potencia = potencia
        self.encendido = False

    def encender(self):
        self.encendido = True

    def apagar(self):
        self.encendido = False

    def __str__(self):
        return f"Motor {self.cilindrada}L {self.tipo_combustible} {self.potencia}HP"


class Automovil:
    def __init__(self, marca: str, modelo: str, anio: int, color: str, motor: Motor):
        # composición: el Automovil crea/posee el Motor; si el coche se destruye, su motor también (en este contexto).
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.motor = motor  # Motor es parte del Automovil

    def encender(self):
        self.motor.encender()
        print("Automóvil encendido.")

    def apagar(self):
        self.motor.apagar()
        print("Automóvil apagado.")

    def acelerar(self, incremento: int):
        if not self.motor.encendido:
            print("No se puede acelerar: motor apagado.")
            return
        print(f"Acelerando... potencia disponible: {self.motor.potencia}HP + incremento {incremento}")

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.anio}) - {self.color} - {self.motor}"


# Prueba rápida
if __name__ == "__main__":
    motor = Motor(2.0, "Gasolina", 150)
    auto = Automovil("Toyota", "Corolla", 2020, "Azul", motor)
    print(auto)
    auto.encender()
    auto.acelerar(10)
    auto.apagar()
    auto.acelerar(5)
