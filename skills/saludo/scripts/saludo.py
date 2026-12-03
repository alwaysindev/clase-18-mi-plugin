import sys
from datetime import date

nombre = " ".join(sys.argv[1:]).strip()
saludo = f"¡Hola, {nombre}, bienvenido a la clase 18!" if nombre else "¡Hola!"

print(saludo, "Hoy es", date.today().strftime("%d/%m/%Y"))
