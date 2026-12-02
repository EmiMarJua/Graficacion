import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.set_aspect('equal')

# Keyframes: posición inicial y final del cuadrado
x0, y0 = 1, 2
x1, y1 = 8, 2

width, height = 1, 1
rect = Rectangle((x0, y0), width, height, fc='tab:blue')
ax.add_patch(rect)

def update(frame):
    # frame va de 0 a 1 (factor de interpolación)
    alpha = frame
    x = (1 - alpha) * x0 + alpha * x1
    y = (1 - alpha) * y0 + alpha * y1
    rect.set_xy((x, y))
    return rect,

frames = np.linspace(0, 1, 60)
ani = FuncAnimation(fig, update, frames=frames, interval=50, blit=True)

plt.title("Tweening 2D (traslación)")
plt.show()