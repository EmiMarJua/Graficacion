#color Homogeneo
import numpy as np
import matplotlib.pyplot as plt

# Coordenadas de un polígono
#x = [1, 4, 6, 3]
#y = [1, 5, 2, 0]

#fig, ax = plt.subplots()

# Relleno homogéneo: color único
#ax.fill(x, y, color='cornflowerblue', edgecolor='black', linewidth=2)
#ax.set_aspect('equal')
#ax.set_title("Relleno de polígono con color homogéneo")
#ax.set_xlim(0, 7)
#ax.set_ylim(-1, 6)
#plt.show()

#Color Degradado

# Vértices del triángulo
v = np.array([[0,0], [1,0], [0.5,0.8]])

# Colores asociados a cada vértice (R, G, B)
C = np.array([[1,0,0], # Rojo
                [0,1,0], # Verde
                [0,0,1]]) # Azul

# Crear una malla de puntos en el triángulo
resolution = 300
x = np.linspace(0, 1, resolution)
y = np.linspace(0, 1, resolution)
X, Y = np.meshgrid(x, y)
points = np.c_[X.ravel(), Y.ravel()]

# Función para calcular coordenadas baricéntricas
def barycentric(p, a, b, c):
    v0 = b - a
    v1 = c - a
    v2 = p - a
    d00 = np.dot(v0, v0)
    d01 = np.dot(v0, v1)
    d11 = np.dot(v1, v1)
    d20 = np.dot(v2, v0)
    d21 = np.dot(v2, v1)
    denom = d00*d11 - d01*d01
    v = (d11*d20 - d01*d21) / denom
    w = (d00*d21 - d01*d20) / denom
    u = 1 - v - w
    return u, v, w

# Generar colores interpolados
img = np.zeros((resolution, resolution, 3))

for i, p in enumerate(points):
    u, v2, w = barycentric(p, v[0], v[1], v[2])
    if u >= 0 and v2 >= 0 and w >= 0:
        color = u*C[0] + v2*C[1] + w*C[2]
        ix, iy = int(p[0]*(resolution-1)), int(p[1]*(resolution-1))
        img[iy, ix] = color
        
plt.imshow(img, origin='lower')
plt.title("Degradado por interpolación en triángulo (baricéntrico)")
plt.axis('off')
plt.show()
