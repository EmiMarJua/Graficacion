import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
rect = Rectangle((5,5), 1, 1, fc='tab:blue')
ax.add_patch(rect)

def on_key(event):
    x, y = rect.get_xy()
    if event.key == 'w':
        rect.set_xy((x, y+0.3))
    elif event.key == 's':
        rect.set_xy((x, y-0.3))
    elif event.key == 'a':
        rect.set_xy((x-0.3, y))
    elif event.key == 'd':
        rect.set_xy((x+0.3, y))
    fig.canvas.draw()

fig.canvas.mpl_connect('key_press_event', on_key)
plt.title("Control 2D por el usuario (WASD)")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
# Vértices de un cubo
cube = np.array([
 [-1,-1,-1], [1,-1,-1], [1,1,-1], [-1,1,-1],
 [-1,-1, 1], [1,-1, 1], [1,1, 1], [-1,1, 1]
])

angle = 0
def draw_cube(ax, R):
 verts = cube @ R.T
 ax.scatter(verts[:,0], verts[:,1], verts[:,2])

def on_key(event):
    global angle
    if event.key == 'left':
        angle -= 0.1
    elif event.key == 'right':
        angle += 0.1
    else:
        return

    R = np.array([
        [np.cos(angle), 0, np.sin(angle)],
        [0, 1, 0],
        [-np.sin(angle), 0, np.cos(angle)]
    ])
    ax.clear()
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_zlim(-2, 2)
    draw_cube(ax, R)
    fig.canvas.draw()

fig.canvas.mpl_connect('key_press_event', on_key)
draw_cube(ax, np.eye(3))
    
    
plt.title("Rotación 3D controlada por el usuario")
plt.show()

