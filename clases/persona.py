class Persona:
    def __init__(self, nombres, apellidos, documento, tipo):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento = documento
        self.tipo = tipo

    def __str__(self):
        return (f"Persona | Nombre: {self.nombres} {self.apellidos} | "
                f"Documento: {self.documento} | Tipo: {self.tipo}")