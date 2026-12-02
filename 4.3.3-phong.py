import numpy as np
import matplotlib.pyplot as plt

# Malla 2D
res = 400
x = np.linspace(-1, 1, res)
y = np.linspace(-1, 1, res)
X, Y = np.meshgrid(x, y)
# "Esfera" implícita: z = sqrt(1 - x^2 - y^2)
R2 = X**2 + Y**2
inside = R2 <= 1.0
Z = np.zeros_like(X)
Z[inside] = np.sqrt(1.0 - R2[inside])
# Normales aproximadas: (x, y, z) normalizados
Nx = np.zeros_like(X); Ny = np.zeros_like(Y); Nz = np.zeros_like(Z)
Nx[inside] = X[inside]
Ny[inside] = Y[inside]
Nz[inside] = Z[inside]

norm = np.sqrt(Nx**2 + Ny**2 + Nz**2)
Nx[inside] /= norm[inside]
Ny[inside] /= norm[inside]
Nz[inside] /= norm[inside]

# Luz desde arriba-derecha
L = np.array([0.5, 0.5, 1.0])
L = L / np.linalg.norm(L)

# Observador al frente (0,0,1)
V = np.array([0.0, 0.0, 1.0])
# Producto punto N·L (difuso)
NL = Nx*L[0] + Ny*L[1] + Nz*L[2]
NL = np.clip(NL, 0, 1)
# Vector reflejado R = 2(N·L)N - L
Rx = 2*NL*Nx - L[0]
Ry = 2*NL*Ny - L[1]
Rz = 2*NL*Nz - L[2]

# Producto punto R·V (especular)
RV = Rx*V[0] + Ry*V[1] + Rz*V[2]
RV = np.clip(RV, 0, 1)
n_shiny = 30 # exponente de brillo
spec = RV**n_shiny
# Combinar componentes
ka, kd, ks = 0.1, 0.8, 0.8
I = np.zeros_like(X)
I[inside] = ka + kd*NL[inside] + ks*spec[inside]
I = np.clip(I, 0, 1)

# Mostrar resultado
fig, ax = plt.subplots(figsize=(5,5))
ax.imshow(I, cmap='gray', origin='lower',
extent=[-1,1,-1,1])
ax.set_title("Sombreado Phong simulado (difuso + especular)")
ax.axis('off')
plt.show()