# -*- coding: utf-8 -*-
import os
import sys
from Lector import cargar_imagen, detectar_color_fondo, obtener_colores_figuras
from Array import analizar_figuras_por_color


def procesar_imagen(ruta_imagen):
    if not ruta_imagen.lower().endswith(".bmp"):
        print("Error: El archivo debe tener extensión .bmp.")
        return

    if not os.path.isfile(ruta_imagen):
        print(f"Error: No existe el archivo '{ruta_imagen}'.")
        return

    try:
        imagen = cargar_imagen(ruta_imagen)
    except FileNotFoundError as e:
        print(e)
        return

    color_fondo = detectar_color_fondo(imagen)
    colores_figuras = obtener_colores_figuras(imagen, color_fondo)
    analizar_figuras_por_color(imagen, colores_figuras)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso incorrecto. Ejecuta:")
        print("python main.py ruta_de_la_imagen.bmp")
    else:
        procesar_imagen(sys.argv[1])