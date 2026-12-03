from operator import ne
import numpy as np
import matplotlib.pyplot as plt
# Luz simulada sobre superficie
#x = np.linspace(-1, 1, 200)
#y = np.linspace(-1, 1, 200)
#X, Y = np.meshgrid(x, y)
#Z = X**2 + Y**2
# Intensidad continua
#light = 1 - Z
# Cuantización (Cel-Shading)
#k = 4
#quantized = np.round(k * light) / k
#fig, axs = plt.subplots(1, 2, figsize=(8,4))
#axs[0].imshow(light, extent=[-1,1,-1,1])
#axs[0].set_title("Sombras continuas")
#axs[1].imshow(quantized, extent=[-1,1,-1,1])
#axs[1].set_title("Cel-Shaded (cuantizado)")
#plt.show()

#--------------------------------------------------#
#--------------------------------------------------#

#import numpy as np
#import matplotlib.pyplot as plt
#from mpl_toolkits.mplot3d import Axes3D
#from matplotlib.animation import FuncAnimation
# Dos figuras simples: puntos formando curva A y B
#t = np.linspace(0, 2*np.pi, 50)
#A = np.array([np.cos(t), np.sin(t), np.zeros_like(t)]).T # círculo plano
#B = np.array([np.cos(t), np.sin(t), 0.5*np.sin(2*t)]).T # forma ondulada
#fig = plt.figure()
#ax = fig.add_subplot(111, projection='3d')
#line, = ax.plot([], [], [], 'o')

#def update(frame):
 #alpha = frame
 #P = (1-alpha)*A + alpha*B
 #line.set_data(P[:,0], P[:,1])
 #line.set_3d_properties(P[:,2])
 #return line,

#ani = FuncAnimation(fig, update, frames=np.linspace(0,1,50), interval=80)
#plt.title("Morphing 3D (forma A → B)")
#plt.show()



#--------------------------------------------------#
#--------------------------------------------------#

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
# Longitudes de huesos
#L1, L2 = 1.5, 1
# Ángulo fijo del primer hueso
#theta1 = np.pi / 6
# Rango de movimiento del segundo hueso (articulación)
#theta2_vals = np.linspace(0, np.pi/2, 60) # de 0° a 90°
# Punto de origen
#x0, y0 = 0, 0
#fig, ax = plt.subplots()
#ax.set_xlim(-0.5, 2.5)
#ax.set_ylim(-0.5, 2.5)
#ax.set_aspect('equal')
#line, = ax.plot([], [], 'o-', lw=3)
#def update(frame):
 #theta2 = theta2_vals[frame]
     # Primer punto articulado (hombro → codo)
 #x1 = x0 + L1 * np.cos(theta1)
 #y1 = y0 + L1 * np.sin(theta1)
 # Segundo punto articulado (codo → mano)
 #x2 = x1 + L2 * np.cos(theta1 + theta2)
 #y2 = y1 + L2 * np.sin(theta1 + theta2)
 ##line.set_data([x0, x1, x2], [y0, y1, y2])
 #return line,
 
#ani = FuncAnimation(fig, update, frames=len(theta2_vals), interval=80,
#blit=True)
#plt.title("Esqueleto 2D articulado en movimiento")
#plt.show()

#--------------------------------------------------#
#5.3.3- Skeletal Animation
#--------------------------------------------------#
# Longitudes de huesos
#L1, L2 = 1.5, 1

#theta1 = np.pi/6
#theta2 = np.pi/4

# Coordenadas articuladas
#x0, y0 = 0, 0
#x1 = x0 + L1*np.cos(theta1)
#y1 = y0 + L1*np.sin(theta1)
#x2 = x1 + L2*np.cos(theta1+theta2)
#y2 = y1 + L2*np.sin(theta1+theta2)

#plt.plot([x0, x1, x2], [y0, y1, y2], 'o-', lw=3)
#plt.axis('equal')
#plt.title("Esqueleto 2D articulado (concepto)")
#plt.show()
#-----------------------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D # needed for 3D projection
# Número de cuadros de la animación
#frames = 80
#t = np.linspace(0, 2*np.pi, frames)

# Trayectoria del torso (ligero avance + altura fija)
#torso_x = 0.1 * t # avance hacia adelante (eje X)
#torso_y = np.zeros_like(t) # sin movimiento lateral (eje Y)
#torso_z = np.ones_like(t) * 1.5 # altura del torso (eje Z)
# Ángulos de las piernas (desfasadas 180°)
#theta_leg_left = 0.5 * np.sin(t) # pierna izquierda
#theta_leg_right = 0.5 * np.sin(t + np.pi) # pierna derecha (opuesta)
# Longitudes de los huesos
#L_thigh = 0.8 # muslo
#L_shin = 0.8 # pierna
#def leg_positions(theta, base_x, base_y, base_z):
 #   """Calcula las posiciones 3D de cadera, rodilla y pie para una pierna.
  #  theta: ángulo de la pierna (balanceo)
   # base_x, base_y, base_z: posición de la cadera
    #"""
    # Cadera
   # x0, y0, z0 = base_x, base_y, base_z
    # Rodilla (rotamos en un plano XZ para simplificar)
   # x1 = x0 + L_thigh * np.sin(theta)
   # y1 = y0
   # z1 = z0 - L_thigh * np.cos(theta)
   # Pie (continúa en la misma dirección)
   # x2 = x1 + L_shin * np.sin(theta)
   # y2 = y0
    #z2 = z1 - L_shin * np.cos(theta)
   # return np.array([[x0, y0, z0],
  #  [x1, y1, z1],
 #   [x2, y2, z2]])
    
# Crear la figura 3D
#fig = plt.figure()
#ax = fig.add_subplot(111, projection='3d')
# Límites fijos de la escena
#ax.set_xlim(0, 2.5)
#ax.set_ylim(-1, 1)
#ax.set_zlim(0, 2)
#ax.set_xlabel('X (avance)')
#ax.set_ylabel('Y (lateral)')
#ax.set_zlabel('Z (altura)')
# Líneas para torso y piernas
#torso_line, = ax.plot([], [], [], 'o-', lw=3, color='tab:orange')
#left_leg_line, = ax.plot([], [], [], 'o-', lw=3, color='tab:blue')
#right_leg_line, = ax.plot([], [], [], 'o-', lw=3, color='tab:green')
#def update(i):
    # Posición del torso en tiempo i
    #tx = torso_x[i]
    #ty = torso_y[i]
    #tz = torso_z[i]
    # Torso: de cadera (tz-1.0) a hombros (tz)
    #torso_line.set_data([tx, tx], [ty, ty])
    ##torso_line.set_3d_properties([tz-1.0, tz])
    # Pierna izquierda
    #left_leg = leg_positions(theta_leg_left[i], tx, ty, tz-1.0)
    #left_leg_line.set_data(left_leg[:,0], left_leg[:,1])
   # left_leg_line.set_3d_properties(left_leg[:,2])
    # Pierna derecha
    #right_leg = leg_positions(theta_leg_right[i], tx, ty, tz-1.0)
   # right_leg_line.set_data(right_leg[:,0], right_leg[:,1])
  #  right_leg_line.set_3d_properties(right_leg[:,2])
 #   return torso_line, left_leg_line,  right_leg_line

#ani = FuncAnimation(fig, update, frames=frames, interval=80, blit=True)
#plt.title("Motion Capture 3D — Caminata (esqueleto simple)")
#plt.show()


import numpy as np
import matplotlib.pyplot as plt
t = np.linspace(0, 4*np.pi, 200)
x = np.sin(t)
y = np.cos(t)
z = t*0.1

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot(x, y, z)
plt.title("Trayectoria simulada de MoCap")
plt.show()

#'''''''''''''''''''''''''''''''''''''''
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D # necesario para 3D

# Datos de la trayectoria
t = np.linspace(0, 4*np.pi, 200)
x = np.sin(t)
y = np.cos(t)
z = t * 0.1

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
# Ajustar límites para que no cambien durante la animación
ax.set_xlim(np.min(x)-0.5, np.max(x)+0.5)
ax.set_ylim(np.min(y)-0.5, np.max(y)+0.5)
ax.set_zlim(np.min(z)-0.5, np.max(z)+0.5)
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
# Línea de trayectoria y punto que se mueve
line, = ax.plot([], [], [], lw=2) # rastro
point, = ax.plot([], [], [], 'o', ms=6) # punto MoCap

def init():
 line.set_data([], [])
 line.set_3d_properties([])
 point.set_data([], [])
 point.set_3d_properties([])
 return line, point
def update(frame):
 # Mostrar la trayectoria recorrida hasta el frame actual
 line.set_data(x[:frame], y[:frame])
 line.set_3d_properties(z[:frame])
 # Punto actual sobre la trayectoria
 point.set_data([x[frame-1]], [y[frame-1]])
 point.set_3d_properties([z[frame-1]])
 return line, point

ani = FuncAnimation(
 fig,
 update,
 frames=len(t),
 init_func=init,
 interval=40, # milisegundos entre frames
 blit=False # blit=False suele ser más estable en 3D
)
plt.title("Trayectoria simulada de MoCap (animada)")
plt.show()

import numpy as np
import matplotlib.pyplot as plt

for i in range(20):
 t = np.linspace(0, 5, 100)
 x = t
 y = np.sin(t + np.random.rand()*2*np.pi) * np.random.rand()
 plt.plot(x, y, alpha=0.5)
 
plt.title("Simulación simple de multitudes (trayectorias)")
plt.show()
#----------------------------------------------------------
# Número de agentes y pasos de tiempo
num_agents = 20
num_steps = 100
# Tiempo compartido
t = np.linspace(0, 5, num_steps)

# Precalcular trayectorias para todos los agentes
x_all = np.zeros((num_agents, num_steps))
y_all = np.zeros((num_agents, num_steps))

for i in range(num_agents):
 phase = np.random.rand() * 2 * np.pi # fase aleatoria
 amp = np.random.rand() # amplitud aleatoria
 x_all[i, :] = t
 y_all[i, :] = np.sin(t + phase) * amp
 
fig, ax = plt.subplots()
ax.set_xlim(t.min(), t.max())
ax.set_ylim(-1.2, 1.2)
ax.set_xlabel("Tiempo / posición X")

ax.set_ylabel("Y")
ax.set_title("Simulación animada de multitudes (trayectorias)")
# Líneas para el rastro y puntos para la posición actual
lines = []
points = []

for i in range(num_agents):
 line_i, = ax.plot([], [], alpha=0.4) # rastro
 point_i, = ax.plot([], [], 'o', alpha=0.8) # agente
 lines.append(line_i)
 points.append(point_i)


def init():
 for line, point in zip(lines, points):
    line.set_data([], [])
    point.set_data([], [])
 return lines + points

def update(frame):
 # frame va de 1 a num_steps-1
 for i in range(num_agents):
    # Rastro hasta el frame actual
    lines[i].set_data(x_all[i, :frame], y_all[i, :frame])
    # Punto actual (¡en listas!)
    points[i].set_data([x_all[i, frame-1]], [y_all[i, frame-1]])
 return lines + points

ani = FuncAnimation(
 fig,
 update,
 frames=range(1, num_steps),
 init_func=init,
 interval=80,
 blit=True
)
plt.show()


# -------------------------------
# Parámetros de la simulación
# -------------------------------
num_agents = 40
num_steps = 300
dt = 0.05 # paso de tiempo
world_size = 10.0 # tamaño de la caja (de -5 a 5 en cada eje)
# Parámetros de comportamiento
separation_radius = 1.0 # radio para evitar colisiones
separation_strength = 0.5 # qué tan fuerte se separan
forward_pref = np.array([1.0, 0.0, 0.0]) # dirección "preferida" (hacia +X)
forward_strength = 0.1
# -------------------------------
# Inicialización de agentes
# -------------------------------
# Posiciones iniciales aleatorias en un cubo
pos = np.random.uniform(-2, 2, size=(num_agents, 3))
# Direcciones iniciales aleatorias
directions = np.random.normal(size=(num_agents, 3))
directions /= np.linalg.norm(directions, axis=1, keepdims=True)
# Velocidades con magnitud distinta por agente
speeds = np.random.uniform(0.5, 1.5, size=(num_agents, 1))
vel = directions * speeds
# -------------------------------
# Configuración de la figura 3D
# -------------------------------
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim(-world_size/2, world_size/2)
ax.set_ylim(-world_size/2, world_size/2)
ax.set_zlim(0, world_size) # altura positiva para que se vea mejor
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Simulación de multitudes 3D con evitación y cámara rotando')
# Dispersión de puntos para los agentes
scatter = ax.scatter(pos[:,0], pos[:,1], pos[:,2])
# -------------------------------
# Funciones de actualización
# -------------------------------
def apply_separation(positions):
    """
    Calcula un vector de separación para cada agente
    en base a los vecinos dentro de un cierto radio.
    """
    sep = np.zeros_like(positions)
    for i in range(num_agents):
        # Vector desde otros agentes hacia i
        diff = positions[i] - positions
        dist = np.linalg.norm(diff, axis=1)
        # Agentes demasiado cercanos (excluyendo a sí mismo)
        neighbors = (dist < separation_radius) & (dist > 0)
        if np.any(neighbors):
            # Promedio de vectores de separación (inversamente proporcional a la distancia)
            sep_vec = np.sum(diff[neighbors] / dist[neighbors, np.newaxis], axis=0)
            sep[i] = sep_vec

    # Normalizar y escalar por la fuerza de separación
    norms = np.linalg.norm(sep, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    sep = (sep / norms) * separation_strength
    return sep


def keep_in_bounds(positions, velocities):
    """
    Mantiene a los agentes dentro de una caja y los rebota ligeramente
    si se acercan demasiado a los bordes.
    """
    for i in range(num_agents):
        for dim in range(3):
            if positions[i, dim] < -world_size/2:
                positions[i, dim] = -world_size/2
                velocities[i, dim] = abs(velocities[i, dim])
            elif positions[i, dim] > world_size/2:
                positions[i, dim] = world_size/2
                velocities[i, dim] = -abs(velocities[i, dim])
            
def update(frame):
    global pos, vel
    # 1) Fuerza de separación para evitar colisiones
    separation_force = apply_separation(pos)
    # 2) Tendencia a avanzar en cierta dirección (como objetivo lejano)
    forward_dir = forward_pref / np.linalg.norm(forward_pref)
    forward_force = np.tile(forward_dir, (num_agents, 1)) * forward_strength
    # 3) Actualizar velocidad
    vel += (separation_force + forward_force) * dt
    # Opcional: limitar la velocidad máxima
    max_speed = 2.0
    speed_norms = np.linalg.norm(vel, axis=1, keepdims=True)
    speed_norms[speed_norms == 0] = 1.0
    vel = vel * np.minimum(1.0, max_speed / speed_norms)
    # 4) Actualizar posición
    pos += vel * dt
    # 5) Mantener dentro de la caja
    keep_in_bounds(pos, vel)
    # 6) Actualizar gráficos (posiciones de los agentes)
    scatter._offsets3d = (pos[:,0], pos[:,1], pos[:,2])
    # 7) Rotar la cámara (azimut va cambiando con el frame)
    ax.view_init(elev=25, azim=frame * 0.8)
    return scatter,

# -------------------------------
# Animación
# -------------------------------
ani = FuncAnimation(
 fig,
 update,
 frames=num_steps,
 interval=50,
 blit=False
)
plt.show()
