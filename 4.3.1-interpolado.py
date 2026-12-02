import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1. Vértices del triángulo
# -----------------------------
A = np.array([0.1, 0.1])
B = np.array([0.9, 0.2])
C = np.array([0.4, 0.9])

# Colores en los vértices (R, G, B)
Ca = np.array([1.0, 0.0, 0.0]) # Rojo
Cb = np.array([0.0, 1.0, 0.0]) # Verde
Cc = np.array([0.0, 0.0, 1.0]) # Azul

# -----------------------------
# 2. Malla de puntos (imagen)
# -----------------------------
res = 400 # resolución de la imagen
xs = np.linspace(0, 1, res)
ys = np.linspace(0, 1, res)
X, Y = np.meshgrid(xs, ys)

# Aplanar para trabajar vectorizado
P = np.stack([X.ravel(), Y.ravel()], axis=1) # (N,2)

# -----------------------------
# 3. Cálculo baricéntrico
# -----------------------------
# Fórmula vectorizada
v0 = B - A
v1 = C - A
d00 = np.dot(v0, v0)
d01 = np.dot(v0, v1)
d11 = np.dot(v1, v1)
denom = d00 * d11 - d01 * d01

v2 = P - A # (N,2)
d20 = np.einsum('ij,j->i', v2, v0) # producto punto fila a fila
d21 = np.einsum('ij,j->i', v2, v1)

v = (d11 * d20 - d01 * d21) / denom
w = (d00 * d21 - d01 * d20) / denom
u = 1.0 - v - w

# -----------------------------
# 4. Máscara: puntos dentro del triángulo
# -----------------------------
inside = (u >= 0) & (v >= 0) & (w >= 0)

# -----------------------------
# 5. Imagen RGB
# -----------------------------
img = np.ones((res, res, 3)) # fondo blanco

# Colores interpolados solo para los puntos dentro
u_i = u[inside][:, np.newaxis] # (M,1)
v_i = v[inside][:, np.newaxis]
w_i = w[inside][:, np.newaxis]

colors = u_i * Ca + v_i * Cb + w_i * Cc # (M,3)

# Asignar a la imagen
img_flat = img.reshape(-1, 3)
img_flat[inside] = colors
img = img_flat.reshape(res, res, 3)

# -----------------------------
# 6. Dibujo
# -----------------------------
fig, ax = plt.subplots(figsize=(5,5))
ax.imshow(img, origin='lower', extent=[0,1,0,1])

# Dibujar el contorno del triángulo y los vértices
tri_x = [A[0], B[0], C[0], A[0]]
tri_y = [A[1], B[1], C[1], A[1]]
ax.plot(tri_x, tri_y, 'k-', linewidth=2)
ax.scatter([A[0], B[0], C[0]],
[A[1], B[1], C[1]],
c=[Ca, Cb, Cc],
s=80, edgecolors='black')

ax.set_aspect('equal')
ax.set_xlim(0,1)
ax.set_ylim(0,1)
ax.set_title("Triángulo con color RGB interpolado")
ax.axis('off')
plt.show()