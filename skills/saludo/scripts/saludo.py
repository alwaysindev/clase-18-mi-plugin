import argparse
from datetime import date

parser = argparse.ArgumentParser(description="Saluda y muestra la fecha")
parser.add_argument("nombre", nargs="?", default="", help="Nombre de la persona")
parser.add_argument("apellido", nargs="?", default="", help="Apellido de la persona")
args = parser.parse_args()

nombre_completo = f"{args.nombre} {args.apellido}".strip()
saludo = f"¡Hola, {nombre_completo}, bienvenido a la clase 18!" if nombre_completo else "¡Hola, bienvenidos a la clase 18!"

print(saludo, "Hoy es", date.today().strftime("%d/%m/%Y"))
