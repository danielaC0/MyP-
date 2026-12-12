# -*- coding: utf-8 -*-
import math
import cv2
import numpy as np
from Clasificacion import clasificacion_de_figuras
from Lector import rgb_a_hexadecimal


def _obtener_pixel_interior(mascara, contorno):
    """Busca un píxel (x, y) garantizado dentro del contorno de la figura."""
    x, y, w, h = cv2.boundingRect(contorno)
    for py in range(y, y + h):
        for px in range(x, x + w):
            if mascara[py, px] == 255 and cv2.pointPolygonTest(contorno, (px, py), False) >= 0:
                return px, py
    return int(contorno[0][0][0]), int(contorno[0][0][1])


def analizar_figuras_por_color(imagen, colores_figuras, area_minima=25):
    figuras_detectadas = []

    for color_bgr in colores_figuras:
        objetivo = np.array(color_bgr, dtype=np.uint8)
        mascara = cv2.inRange(imagen, objetivo, objetivo)

        contornos, _ = cv2.findContours(mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for contorno in contornos:
            area = cv2.contourArea(contorno)
            if area < area_minima:
                continue

            perimetro = cv2.arcLength(contorno, True)
            if perimetro == 0:
                continue

            circularidad = (4.0 * math.pi * area) / (perimetro * perimetro)
            aproximacion = cv2.approxPolyDP(contorno, 0.03 * perimetro, True)
            puntas = len(aproximacion)

            categoria = clasificacion_de_figuras(puntas, circularidad)

            px, py = _obtener_pixel_interior(mascara, contorno)
            b, g, r = [int(v) for v in imagen[py, px]]
            hex_color = rgb_a_hexadecimal(r, g, b)

            figuras_detectadas.append({
                "categoria": categoria,
                "hex": hex_color,
                "area": area
            })

    if not figuras_detectadas:
        print("No se detectaron figuras en la imagen.")
        return

    print(f"Se encontraron {len(figuras_detectadas)} figura(s). Analizando...")
    print("-" * 30)

    for i, fig in enumerate(figuras_detectadas, start=1):
        print(f"Figura {i}:")
        print(f"  - Categoría: {fig['categoria']}")
        print(f"  - Color (Hex): {fig['hex']}")
        print("-" * 30)