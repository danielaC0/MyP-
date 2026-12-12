# -*- coding: utf-8 -*-
import cv2
import numpy as np


def cargar_imagen(ruta_imagen):
    imagen = cv2.imread(ruta_imagen, cv2.IMREAD_COLOR)
    if imagen is None:
        raise FileNotFoundError(
            f"Error: No se pudo cargar la imagen '{ruta_imagen}'. Verifica la ruta y que sea un .bmp válido."
        )
    return imagen


def detectar_color_fondo(imagen):
    """Detecta el color BGR predominante en los bordes de la imagen."""
    alto, ancho, _ = imagen.shape
    bordes = np.concatenate([
        imagen[0, :, :],
        imagen[alto - 1, :, :],
        imagen[:, 0, :],
        imagen[:, ancho - 1, :]
    ], axis=0)

    colores, conteos = np.unique(bordes, axis=0, return_counts=True)
    color_fondo = colores[np.argmax(conteos)]
    return tuple(int(c) for c in color_fondo)


def obtener_colores_figuras(imagen, color_fondo):
    """Devuelve la lista de colores BGR únicos presentes en la imagen distintos al fondo."""
    pixeles = imagen.reshape(-1, 3)
    colores_unicos = np.unique(pixeles, axis=0)

    colores_figuras = []
    for bgr in colores_unicos:
        tupla_bgr = (int(bgr[0]), int(bgr[1]), int(bgr[2]))
        if tupla_bgr != color_fondo:
            colores_figuras.append(tupla_bgr)
    return colores_figuras


def rgb_a_hexadecimal(red, green, blue):
    return "#{:02X}{:02X}{:02X}".format(int(red), int(green), int(blue))
