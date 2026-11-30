import matplotlib.pyplot as plt
import numpy as np
from collections import deque

# Vértices del polígono
#x = [2, 6, 4]
#y = [2, 5, 8]

#fig, ax = plt.subplots()
#ax.fill(x, y, color='darkblue', edgecolor='black', linewidth=2)
#ax.set_xlim(0, 10)
#ax.set_ylim(0, 10)
#ax.set_aspect('equal', 'box')
#ax.set_title("Relleno de un triángulo mediante barrido (Scanline Fill)")
#plt.show()

#Flood Fill 

# Crear una matriz (imagen) con fondo blanco
img = np.ones((100, 100, 3))

# Dibujar un cuadrado negro (borde)
img[30:70, [30,69]] = 0
img[[30,69], 30:70] = 0

def flood_fill(image, x, y, fill_color):
    target_color = image[x, y].copy()
    if np.all(target_color == fill_color): return
    h, w, _ = image.shape
    q = deque([(x, y)])
    while q:
        cx, cy = q.popleft()
        if cx < 0 or cy < 0 or cx >= h or cy >= w: continue
        if np.all(image[cx, cy] == target_color):
            image[cx, cy] = fill_color
            q.extend([(cx+1,cy),(cx-1,cy),(cx,cy+1),(cx,cy-1)])

# Aplicar relleno desde el interior
flood_fill(img, 50, 50, np.array([1,0,0])) # rojo

plt.imshow(img)
plt.title("Relleno tipo Flood Fill (propagación desde el interior)")
plt.axis("off")
plt.show()

