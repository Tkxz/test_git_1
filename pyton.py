#hola
class alumno:
    def __init__(self, nombre, edad, rut):
        self.nombre = nombre
        self.edad = edad
        self.rut = rut

    def agregar_curso(self):
        return "el curso de" + " " + self.nombre + " " + "es" + " " + "4°F"
    def agregar_carrera(self):
        return "la carrera de" + " " + self.nombre + " " + "es" + " " + "programacion"

estudiante1 = alumno("damian", "17", "22.678.234-k")
print(estudiante1.agregar_curso())
print("|==================================|")
print(estudiante1.agregar_carrera())