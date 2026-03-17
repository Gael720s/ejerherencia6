from clases.persona import Persona

class Cliente(Persona):
    def __init__(self, nombres, apellidos, documento, tipo, categoria):
        super().__init__(nombres, apellidos, documento, tipo)
        self.categoria = categoria
        self.codigo = self.generarCodigo()

    def generarCodigo(self):
        return f"C-{self.documento}"

    def __str__(self):
        return (f"Cliente | Nombre: {self.nombres} {self.apellidos} | "
                f"Documento: {self.documento} | Tipo: {self.tipo} | "
                f"Categoría: {self.categoria} | Código: {self.codigo}")