
# -------------------------------------------------
# Practica: 6 - Eliminacion de Caras Ocultas
#
# Materia: Graficacion
# Numero de Control: 24130806 - 24130835 - 24130899 - 23130619
# Nombre de los Integrantes: Marcial Juarez Jose Emiliano, Fernando
#Garza Rodriguez, Daniel Abisai Peralta Luevanos, Sayra Jeraldine
#Gomez Mares
#
# Objetivo:
# Implementar un algoritmo de eliminacion de caras
# ocultas mediante el calculo del vector normal,
# determinando la visibilidad de las caras de un
# objeto tridimensional durante su rotacion sobre
# el eje Y.
#
# Herramientas:
# Python, NumPy y Matplotlib
# -------------------------------------------------

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.animation import FuncAnimation

# 1. Lectura del objeto 3D desde archivo de texto

def cargar_objeto(nombre_archivo):

    with open(nombre_archivo, 'r') as archivo:
        lineas = [linea.strip() for linea in archivo
                  if linea.strip() and not linea.strip().startswith('#')]

    posicion = 0

    # Leer cantidad de vertices
    cantidad_vertices = int(lineas[posicion])
    posicion += 1

    vertices = []

    for i in range(cantidad_vertices):
        coordenadas = list(map(float, lineas[posicion].split()))
        vertices.append(coordenadas)
        posicion += 1

    # Leer cantidad de caras
    cantidad_caras = int(lineas[posicion])
    posicion += 1

    caras = []

    for i in range(cantidad_caras):
        datos = list(map(int, lineas[posicion].split()))
        cantidad = datos[0]

        if len(datos) != cantidad + 1:
            raise ValueError("Formato incorrecto en una cara.")

        caras.append(datos[1:])
        posicion += 1

    return np.array(vertices, dtype=float), caras


# 2. Calculo del vector normal de cada cara

def calcular_normal(vertices, cara):

    P1 = vertices[cara[0]]
    P2 = vertices[cara[1]]
    P3 = vertices[cara[2]]

    # Producto cruz
    N = np.cross(P2 - P1, P3 - P1)

    magnitud = np.linalg.norm(N)

    if magnitud == 0:
        return None

    # Normalizar el vector
    return N / magnitud


# 3. Determinar si una cara es visible

def cara_visible(vertices, cara, observador):

    N = calcular_normal(vertices, cara)

    if N is None:
        return False

    # Centro de la cara
    centro = np.mean(vertices[cara], axis=0)

    # Vector dirigido del observador hacia la cara
    V = centro - observador

    # Producto punto
    resultado = np.dot(N, V)

    # Condicion indicada en la practica
    return resultado < 0


# 4. Rotacion sobre el eje Y

def rotar_y(vertices, theta):

    c = np.cos(theta)
    s = np.sin(theta)

    matriz_rotacion = np.array([
        [c,  0, s],
        [0,  1, 0],
        [-s, 0, c]
    ])

    # Centro del objeto para rotarlo sobre su propio eje
    centro = np.mean(vertices, axis=0)

    vertices_centrados = vertices - centro

    vertices_rotados = vertices_centrados @ matriz_rotacion.T

    return vertices_rotados + centro


# 5. Cargar el objeto desde el archivo

vertices, caras = cargar_objeto("cubo.txt")

# Posicion del observador
observador = np.array([0.5, 0.5, -5.0])

# Centro del objeto
centro = np.mean(vertices, axis=0)

# 6. Configuracion de la grafica

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

# Coleccion de caras
coleccion = Poly3DCollection([],alpha=0.65,facecolor='skyblue',edgecolor='black',linewidth=1.5)

ax.add_collection3d(coleccion)

# Limites de los ejes
ax.set_xlim(-1, 2)
ax.set_ylim(-1, 2)
ax.set_zlim(-1, 2)

ax.set_box_aspect((1, 1, 1))

ax.set_xlabel("Eje X")
ax.set_ylabel("Eje Y")
ax.set_zlabel("Eje Z")

ax.view_init(elev=25, azim=-60)

# 7. Animacion y actualizacion de caras visibles

def actualizar(frame):

    # Convertir angulo a radianes
    theta = np.radians(frame)

    # Rotar vertices
    vertices_rotados = rotar_y(vertices, theta)

    caras_visibles = []

    # Revisar cada cara del objeto
    for cara in caras:

        if cara_visible(vertices_rotados, cara, observador):

            caras_visibles.append(vertices_rotados[cara])

    # Dibujar unicamente las caras visibles
    coleccion.set_verts(caras_visibles)

    ax.set_title(
        f"Eliminacion de Caras Ocultas - Rotacion Y: {frame} grados\n"
        f"Caras visibles: {len(caras_visibles)} de {len(caras)}",
        pad=25,
        fontsize=11)

    return coleccion,


# 8. Ejecutar animacion

ani = FuncAnimation(fig, actualizar, frames=range(0, 360, 3), interval=100, blit=False)

plt.subplots_adjust(top=0.82)
plt.show()