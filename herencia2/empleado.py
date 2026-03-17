from clases.persona import Persona

class Empleado(Persona):
    def __init__(self, nombres, apellidos, documento, tipo, tipoContrato, sueldo):
        super().__init__(nombres, apellidos, documento, tipo)
        self.tipoContrato = tipoContrato
        self.sueldo = sueldo

    def calcularSueldo(self):
        # ejemplo simple (puedes cambiarlo si quieres lucirte)
        if self.tipoContrato.lower() == "temporal":
            return self.sueldo * 0.9
        return self.sueldo

    def __str__(self):
        return (f"Empleado | Nombre: {self.nombres} {self.apellidos} | "
                f"Documento: {self.documento} | Tipo: {self.tipo} | "
                f"Contrato: {self.tipoContrato} | Sueldo: {self.calcularSueldo()}")