from operator import ne

import numpy as np
import matplotlib.pyplot as plt
# Luz simulada sobre superficie
x = np.linspace(-1, 1, 200)
y = np.linspace(-1, 1, 200)
X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2
# Intensidad continua
light = 1 - Z
# Cuantización (Cel-Shading)
k = 4
quantized = np.round(k * light) / k
fig, axs = plt.subplots(1, 2, figsize=(8,4))
axs[0].imshow(light, extent=[-1,1,-1,1])
axs[0].set_title("Sombras continuas")
axs[1].imshow(quantized, extent=[-1,1,-1,1])
axs[1].set_title("Cel-Shaded (cuantizado)")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
# Dos figuras simples: puntos formando curva A y B
t = np.linspace(0, 2*np.pi, 50)
A = np.array([np.cos(t), np.sin(t), np.zeros_like(t)]).T # círculo plano
B = np.array([np.cos(t), np.sin(t), 0.5*np.sin(2*t)]).T # forma ondulada
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
line, = ax.plot([], [], [], 'o')

def update(frame):
 alpha = frame
 P = (1-alpha)*A + alpha*B
 line.set_data(P[:,0], P[:,1])
 line.set_3d_properties(P[:,2])
 return line,

ani = FuncAnimation(fig, update, frames=np.linspace(0,1,50), interval=80)
plt.title("Morphing 3D (forma A → B)")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
# Longitudes de huesos
L1, L2 = 1.5, 1

theta1 = np.pi/6
theta2 = np.pi/4
# Coordenadas articuladas
x0, y0 = 0, 0
x1 = x0 + L1*np.cos(theta1)
y1 = y0 + L1*np.sin(theta1)
x2 = x1 + L2*np.cos(theta1+theta2)
y2 = y1 + L2*np.sin(theta1+theta2)
plt.plot([x0, x1, x2], [y0, y1, y2], 'o-', lw=3)
plt.axis('equal')
plt.title("Esqueleto 2D articulado (concepto)")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
# Longitudes de huesos
L1, L2 = 1.5, 1
# Ángulo fijo del primer hueso
theta1 = np.pi / 6
# Rango de movimiento del segundo hueso (articulación)
theta2_vals = np.linspace(0, np.pi/2, 60) # de 0° a 90°
# Punto de origen
x0, y0 = 0, 0
fig, ax = plt.subplots()
ax.set_xlim(-0.5, 2.5)
ax.set_ylim(-0.5, 2.5)
ax.set_aspect('equal')
line, = ax.plot([], [], 'o-', lw=3)
def update(frame):
 theta2 = theta2_vals[frame]
     # Primer punto articulado (hombro → codo)
 x1 = x0 + L1 * np.cos(theta1)
 y1 = y0 + L1 * np.sin(theta1)
 # Segundo punto articulado (codo → mano)
 x2 = x1 + L2 * np.cos(theta1 + theta2)
 y2 = y1 + L2 * np.sin(theta1 + theta2)
 line.set_data([x0, x1, x2], [y0, y1, y2])
 return line,
 
ani = FuncAnimation(fig, update, frames=len(theta2_vals), interval=80,
blit=True)
plt.title("Esqueleto 2D articulado en movimiento")
plt.show()