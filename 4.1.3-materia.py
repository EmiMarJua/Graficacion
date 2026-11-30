#import numpy as np
#import matplotlib.pyplot as plt

#fig, ax = plt.subplots(figsize=(6,6))

# Polígono irregular
#verts = np.array([[1,1], [4,1], [5,3], [3,5], [1,4]])

# Textura (tablero)
#texture = np.zeros((400,400,3))

#for i in range(0,400,40):
#    for j in range(0,400,40):
#        if ((i//40 + j//40) % 2) == 0:
#            texture[i:i+40, j:j+40] = [1,1,1]
#        else:
#            texture[i:i+40, j:j+40] = [0,0,0]
            
# Dibujar la textura PRIMERO
#img = ax.imshow(texture, extent=[1,5,1,5])

# Polígono SOLO con borde
#poly = plt.Polygon(verts, closed=True, fill=False, edgecolor='red', linewidth=3)
#ax.add_patch(poly)

# Recortar la textura con el polígono
#img.set_clip_path(poly)

#ax.set_xlim(0,6)
#ax.set_ylim(0,6)
#ax.set_aspect('equal')
#ax.set_title("Textura recortada por un polígono")
#plt.show()

#FIGURA EN 3D

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D # necesario para activar 3D

 #-----------------------------------
# 1. Cargar la textura desde un archivo
# -----------------------------------
# Asegúrate de tener un archivo "textura.png" en el mismo directorio
img = plt.imread("ejemplo2.jpg") # puede ser .jpg, .png, etc.

# Normalizar si está en 0–255
if img.dtype == np.uint8:
    img = img.astype(np.float32) / 255.0

h, w = img.shape[:2]

#-----------------------------------
# 2. Crear una "pared" (plano) 3D
# -----------------------------------
# Usamos tantas divisiones como píxeles para mapear 1:1
x = np.linspace(0, 1, w)
y = np.linspace(0, 1, h)
X, Y = np.meshgrid(x, y)

# Plano vertical en Z
Z = np.zeros_like(X) # z = 0 → una pared en el plano XY

# -----------------------------------
# 3. Crear la figura 3D y aplicar la textura
# -----------------------------------
fig = plt.figure(figsize=(7, 6))
ax = fig.add_subplot(111, projection='3d')

# plot_surface admite un array de facecolors con misma forma que X,Y,Z
ax.plot_surface(X, Y, Z, rstride=1, cstride=1, facecolors=img, linewidth=0, antialiased=False)

# Ajustes de vista
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Ejemplo 3D: plano texturizado con imagen")

# Mover un poco la cámara para que se vea en perspectiva
ax.view_init(elev=20, azim=-45)

plt.tight_layout()
plt.show()
