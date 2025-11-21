# ej3_estudiantes_cursos.py

class Curso:
    def __init__(self, nombre: str, codigo: str, creditos: int):
        self.nombre = nombre
        self.codigo = codigo
        self.creditos = creditos
        self.estudiantes = []  # lista de objetos Estudiante

    def agregar_estudiante(self, estudiante: "Estudiante"):
        if estudiante not in self.estudiantes:
            self.estudiantes.append(estudiante)
            estudiante.matricular_en(self)

    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({len(self.estudiantes)} estudiantes)"


class Estudiante:
    def __init__(self, nombre: str, codigo_estudiantil: str, carrera: str):
        self.nombre = nombre
        self.codigo = codigo_estudiantil
        self.carrera = carrera
        self.cursos = []  # lista de objetos Curso

    def matricular_en(self, curso: Curso):
        if curso not in self.cursos:
            self.cursos.append(curso)
            if self not in curso.estudiantes:
                curso.estudiantes.append(self)

    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({self.carrera})"


# Prueba rápida
if __name__ == "__main__":
    e1 = Estudiante("Ana", "E001", "Ingeniería")
    e2 = Estudiante("Luis", "E002", "Matemáticas")
    c1 = Curso("Algoritmos", "C101", 4)
    c2 = Curso("Álgebra", "C102", 3)

    c1.agregar_estudiante(e1)
    c1.agregar_estudiante(e2)
    e2.matricular_en(c2)

    print(c1)
    print(c2)
    print(e1, "Cursos:", [c.codigo for c in e1.cursos])
    print(e2, "Cursos:", [c.codigo for c in e2.cursos])
