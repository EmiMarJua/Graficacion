import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(-1.5, 1.5)

# Trayectoria
t_vals = np.linspace(0, 10, 200)
x_vals = t_vals
y_vals = np.sin(t_vals)

# Cuántos "fantasmas" mostrar
trail_length = 8
points = [ax.plot([], [], 'o', alpha=0.2 + 0.1*i)[0] for i in range(trail_length)]

def update(frame_index):
    for i, pt in enumerate(points):
        idx = frame_index - i
        if idx < 0:
            pt.set_data([], [])
    else:
         x = x_vals[idx]
         y = y_vals[idx]
         pt.set_data([x], [y])
    return points

ani = FuncAnimation(fig, update, frames=len(t_vals), interval=40, blit=True)

plt.title("Simulación de Onion Skinning (rastro de posiciones)")
plt.show()
            