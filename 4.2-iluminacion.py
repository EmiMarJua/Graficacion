import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Crear malla esférica
theta = np.linspace(0, np.pi, 200)
phi = np.linspace(0, 2*np.pi, 200)
theta, phi = np.meshgrid(theta, phi)

# Coordenadas 3D
x = np.sin(theta) * np.cos(phi)
y = np.sin(theta) * np.sin(phi)
z = np.cos(theta)

# Vector de luz
L = np.array([0, 0, 1])

# Difusa = producto punto con la normal
diffuse = np.maximum(0, z * L[2])

# Intensidad final
I = 0.2 + 0.8 * diffuse

# Graficar esfera 3D
fig = plt.figure(figsize=(6,6))
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(x, y, z, facecolors=plt.cm.gray(I), rstride=1, cstride=1)

ax.set_title("Esfera Iluminada (Ambiental + Difusa)")
ax.set_axis_off()
plt.show()