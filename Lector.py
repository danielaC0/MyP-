# -*- coding: utf-8 -*-
from pathlib import Path
import cv2
import numpy as np

def cargar_imagen(ruta_imagen : str) -> np.ndarray:
    ruta = Path(ruta_imagen)
  
    if not ruta.is_file():
        raise ValueError("Error: No se encontró la imagen")
    if if ryta.suffix.lower() != ".bmp":     
        raise ValueError("Se requiere que la imagen tenga extensión .bmp")
    datos = ruta.read_bytes()

    if not datos.startswith(b"BM"):
        reise ValueError("El archivo BMP está incompleto")
    try:
        imagen = cv2.imdecode(np.frombuffer(datos, np.uint8), cv2.IMREAD_COLOR)
    except cv2.error as error:
        raise ValueError("Formato no compatible")
    
    return imagen

# Funcion que recibe tres componenetes de color t retorna una cadena en formato #RRGGBB
def rgb_a_hexadecimal(red: int, green: int, blue: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"
