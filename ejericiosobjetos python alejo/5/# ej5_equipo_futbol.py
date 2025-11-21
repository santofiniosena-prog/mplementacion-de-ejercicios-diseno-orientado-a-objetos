# ej5_equipo_futbol.py

class Jugador:
    def __init__(self, nombre: str, posicion: str, edad: int, numero: int):
        self.nombre = nombre
        self.posicion = posicion
        self.edad = edad
        self.numero = numero

    def __str__(self):
        return f"{self.numero} - {self.nombre} ({self.posicion})"


class EquipoFutbol:
    def __init__(self, nombre: str, ciudad: str, entrenador: str):
        self.nombre = nombre
        self.ciudad = ciudad
        self.entrenador = entrenador
        self.jugadores = []  # agregación: jugadores pueden existir fuera del equipo

    def agregar_jugador(self, jugador: Jugador):
        if jugador not in self.jugadores:
            self.jugadores.append(jugador)

    def remover_jugador(self, jugador: Jugador):
        if jugador in self.jugadores:
            self.jugadores.remove(jugador)

    def mostrar_plantilla(self):
        for j in self.jugadores:
            print(j)

# Prueba rápida
if __name__ == "__main__":
    j1 = Jugador("Andrés", "Delantero", 24, 9)
    j2 = Jugador("Pedro", "Defensa", 28, 4)
    equipo = EquipoFutbol("Tigres", "Bogotá", "Sr. Gómez")
    equipo.agregar_jugador(j1)
    equipo.agregar_jugador(j2)
    print("Plantilla del equipo:")
    equipo.mostrar_plantilla()
    # Jugador existe fuera del equipo
    equipo.remover_jugador(j2)
    print("Después de transferir a Pedro:")
    equipo.mostrar_plantilla()
    print("Pedro sigue existiendo como objeto:", j2)
