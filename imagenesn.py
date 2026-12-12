import cv2
import numpy as np

# 1. Fondo terracota uniforme (BGR: 12, 54, 191 -> Hex: #BF360C)
img = np.full((600, 800, 3), (12, 54, 191), dtype=np.uint8)

# 2. Rectángulo (C) - Azul
cv2.rectangle(img, (90, 60), (270, 160), (229, 115, 57), -1, cv2.LINE_8)

# 3. Triángulo (T) - Blanco
pts_tri = np.array([
    [350, 160], [490, 160], [420, 55]
], np.int32)
cv2.fillPoly(img, [pts_tri], (245, 245, 245), cv2.LINE_8)

# 4. Círculo (O) - Amarillo
cv2.circle(img, (640, 110), 55, (0, 235, 255), -1, cv2.LINE_8)

# 5. Figura cóncava / flecha o forma en L irregular (X) - Verde
pts_concava = np.array([
    [110, 310], [250, 310], [250, 360], [170, 360],
    [170, 440], [110, 440]
], np.int32)
cv2.fillPoly(img, [pts_concava], (76, 175, 80), cv2.LINE_8)

# 6. Trapecio (C) - Violeta
pts_trap = np.array([
    [360, 320], [500, 320], [530, 420], [330, 420]
], np.int32)
cv2.fillPoly(img, [pts_trap], (212, 37, 233), cv2.LINE_8)

# Guardar como .bmp puro
cv2.imwrite("imagen_prueba_terracota.bmp", img)
print("Listo: imagen_prueba_terracota.bmp generada.")