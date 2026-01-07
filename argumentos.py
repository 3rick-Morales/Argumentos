#import sys
#print("Número de argumentos:", len(sys.argv))
#print("Argumentos:", sys.argv)


#import argparse

#parser = argparse.ArgumentParser(description="Un ejemplo de manejo de argumentos.")
#parser.add_argument('--nombre', type=str, help="Tu nombre")
#parser.add_argument('--edad', type=int, help="Tu edad")

#args = parser.parse_args()

#print(f"Hola {args.nombre}, tienes {args.edad} años.")
#manejo de error
#parser.add_argument('--edad', type=int, required=True, help="Edad del usuario (requerida)")

#import argparse

#parser = argparse.ArgumentParser(description="Ejemplo con argumentos posicionales y opcionales.")
#parser.add_argument('archivo', type=str, help="Archivo de entrada")
#parser.add_argument('--verbose', action='store_true', help="Mostrar detalles adicionales")

#args = parser.parse_args()
#
#print(f"Procesando archivo: {args.archivo}")
#if args.verbose:
#    print("Modo detallado activado.")


import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="Ejemplo de manejo de archivos.")
parser.add_argument('archivo', type=str, help="Ruta al archivo")
args = parser.parse_args()

archivo = Path(args.archivo)
if archivo.exists():
    print(f"El archivo {archivo} existe.")
else:
    print(f"El archivo {archivo} no se encuentra.")
