import numpy as np
import matplotlib.pyplot as plt

# Malla 2D
x = np.linspace(-1, 1, 200)
y = np.linspace(-1, 1, 200)
X, Y = np.meshgrid(x, y)

# Superficie curva (como una colina)
Z = X**2 + Y**2

# Luz simulada: valores entre 0 y 1 dentro del círculo
light = 1 - Z
light = np.clip(light, 0, 1)

# Máscara: puntos dentro del círculo (donde hay luz)
mask = light > 0
fig, axs = plt.subplots(1, 2, figsize=(10,4))

# ---------- Flat (con círculo) ----------
flat_val = 0.6 # intensidad constante dentro del círculo

flat_img = np.zeros_like(light) # fondo negro
flat_img[mask] = flat_val # solo el círculo en gris

axs[0].imshow(flat_img, cmap='gray', vmin=0, vmax=1)
axs[0].set_title("Flat (círculo con color uniforme)")
axs[0].axis('off')

# ---------- Gouraud (degradado) ----------
gouraud_img = np.zeros_like(light)
gouraud_img[mask] = light[mask] # dentro del círculo, degradado


axs[1].imshow(gouraud_img, cmap='gray', vmin=0, vmax=1)
axs[1].set_title("Gouraud (degradado)")
axs[1].axis('off')

plt.show()
