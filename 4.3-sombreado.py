import numpy as np
import matplotlib.pyplot as plt

# Simulación de iluminación sobre una superficie 2D
x = np.linspace(-1, 1, 200)
y = np.linspace(-1, 1, 200)
X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2 # superficie curva
light = (1 - Z)
light = np.clip(light, 0, 1)
fig, axs = plt.subplots(1, 3, figsize=(12,4))
# Flat
axs[0].imshow(np.mean(light)*np.ones_like(light), cmap='gray')
axs[0].set_title("Flat")
# Gouraud (aprox interpolada)
axs[1].imshow(light, cmap='gray')
axs[1].set_title("Gouraud (simulado)")

# Phong (simulado con gamma)
axs[2].imshow(light**2, cmap='gray')
axs[2].set_title("Phong (simulado)")
for ax in axs:
 ax.axis('off')
plt.show()