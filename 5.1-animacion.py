import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)

p, = ax.plot([], [], 'ro')

def init():
    p.set_data([], [])
    return p,

def update(frame):
    x = frame
    y = np.sin(frame)
    p.set_data([x], [y]) # AHORA SON SECUENCIAS
    return p,

ani = FuncAnimation(fig, update,
frames=np.linspace(0, 10, 100),
init_func=init,
interval=50)

plt.title("Animación 2D básica")
plt.show()