from herencia1.cliente import Cliente
from herencia2.empleado import Empleado

print("=== MENÚ PERSONAS ===")
print("1. Cliente")
print("2. Empleado")

opcion = input("Elige una opción: ")

if opcion == "1":
    nombres = input("Nombres: ")
    apellidos = input("Apellidos: ")
    documento = input("Documento: ")
    tipo = input("Tipo de documento: ")
    categoria = input("Categoría: ")

    persona = Cliente(nombres, apellidos, documento, tipo, categoria)

elif opcion == "2":
    nombres = input("Nombres: ")
    apellidos = input("Apellidos: ")
    documento = input("Documento: ")
    tipo = input("Tipo de documento: ")
    tipoContrato = input("Tipo de contrato (temporal/permanente): ")
    sueldo = float(input("Sueldo base: "))

    persona = Empleado(nombres, apellidos, documento, tipo, tipoContrato, sueldo)

else:
    print("Opción inválida")
    exit()

print("\n=== RESULTADO ===")
print(persona)