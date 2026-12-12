# -*- coding: utf-8 -*-

def clasificacion_de_figuras(puntas, circularidad):
    """
    Clasifica una figura en:
      - 'T': Triángulo (3 lados)
      - 'C': Cuadrilátero (4 lados)
      - 'O': Círculo (alta circularidad y sin esquinas poligonales marcadas)
      - 'X': Otros
    """
    if puntas == 3:
        return "T"
    if puntas == 4:
        return "C"
    # Un círculo ideal tiene circularidad cercana a 1.0; con píxeles discretos suele rondar >= 0.78
    if circularidad >= 0.78 and puntas >= 6:
        return "O"
    return "X"