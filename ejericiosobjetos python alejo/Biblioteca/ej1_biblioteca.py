

class Libro:
    def __init__(self, titulo: str, autor: str, anio: int, paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.paginas = paginas
        self.disponible = True  # True = disponible, False = prestado

    def prestar(self) -> bool:
        """Marca el libro como prestado si está disponible. Devuelve True si tuvo éxito."""
        if self.disponible:
            self.disponible = False
            return True
        return False

    def devolver(self) -> bool:
        """Marca el libro como disponible."""
        if not self.disponible:
            self.disponible = True
            return True
        return False

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - {estado}"


# Prueba rápida
if __name__ == "__main__":
    libro = Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967, 417)
    print(libro)
    ok = libro.prestar()
    print("Prestado OK?", ok, "|", libro)
    ok = libro.prestar()
    print("Intento prestar de nuevo:", ok)
    ok = libro.devolver()
    print("Devolver OK?", ok, "|", libro)
