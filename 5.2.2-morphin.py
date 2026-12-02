import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')

# Número de puntos en el contorno
n = 200
theta = np.linspace(0, 2*np.pi, n)
# Contorno 1: círculo
x_circle = np.cos(theta)
y_circle = np.sin(theta)
# Contorno 2: "cuadrado redondeado" aproximado
x_square = np.sign(np.cos(theta))
y_square = np.sign(np.sin(theta))
line, = ax.plot([], [], lw=2)

def update(frame):
    alpha = frame # 0..1
    x = (1 - alpha) * x_circle + alpha * x_square
    y = (1 - alpha) * y_circle + alpha * y_square
    line.set_data(x, y)
    return line,

frames = np.linspace(0, 1, 60)
ani = FuncAnimation(fig, update, frames=frames, interval=80, blit=True)

plt.title("Morphing: círculo → cuadrado")
plt.show()
