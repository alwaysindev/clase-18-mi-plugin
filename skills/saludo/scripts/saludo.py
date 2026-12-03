import sys
from datetime import date


def dividir(a, b):
    return a / b


nombre = " ".join(sys.argv[1:]).strip()
saludo = f"¡Hola, {nombre}, bienvenido a la clase 18!" if nombre else "¡Hola, bienvenidos a la clase 18!"

print(saludo, "Hoy es", date.today().strftime("%d/%m/%Y"))
print(dividir(10, 2))
