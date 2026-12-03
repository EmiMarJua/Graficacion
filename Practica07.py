"""
Practica 7: Aplicacion de color y uso de una fuente de luz
Materia: Graficacion

Objetivo:
Aplicar color e iluminacion difusa tipo Lambert a las caras de un
objeto tridimensional, calculando la intensidad luminosa mediante
el vector normal de cada cara y una fuente de luz puntual.

Requisitos: pip install numpy matplotlib

"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


# ------------------------------------------------------------
# 1. Construccion del objeto tridimensional
# ------------------------------------------------------------

def crear_cubo():
    """Regresa los vertices, las aristas y las caras de un cubo unitario."""

    vertices = np.array([
        [0, 0, 0],  # 0
        [1, 0, 0],  # 1
        [1, 1, 0],  # 2
        [0, 1, 0],  # 3
        [0, 0, 1],  # 4
        [1, 0, 1],  # 5
        [1, 1, 1],  # 6
        [0, 1, 1]   # 7
    ], dtype=float)

    # Cada par indica los indices de los vertices de una arista.
    aristas = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    # Los vertices de cada cara estan ordenados para que la normal
    # apunte hacia el exterior del cubo.
    caras = [
        [0, 3, 2, 1],  # Inferior
        [4, 5, 6, 7],  # Superior
        [0, 1, 5, 4],  # Frontal
        [3, 7, 6, 2],  # Posterior
        [1, 2, 6, 5],  # Derecha
        [0, 4, 7, 3]   # Izquierda
    ]

    nombres_caras = [
        "Inferior", "Superior", "Frontal",
        "Posterior", "Derecha", "Izquierda"
    ]

    # Cada cara parte de un color diferente.
    colores_base = [
        (0.20, 0.55, 0.90),  # Azul
        (0.20, 0.75, 0.55),  # Verde
        (0.95, 0.45, 0.25),  # Naranja
        (0.65, 0.40, 0.85),  # Morado
        (0.95, 0.75, 0.20),  # Amarillo
        (0.85, 0.35, 0.55)   # Rosa
    ]

    return vertices, aristas, caras, nombres_caras, colores_base


# ------------------------------------------------------------
# 2. Calculo del vector normal de cada cara
# ------------------------------------------------------------

def calcular_normal(vertices, cara):
    """
    Calcula la normal usando el producto cruz:
        N = (P2 - P1) x (P3 - P1)

    La normal se normaliza para facilitar el calculo de iluminacion.
    """

    punto_1 = vertices[cara[0]]
    punto_2 = vertices[cara[1]]
    punto_3 = vertices[cara[2]]

    normal = np.cross(punto_2 - punto_1, punto_3 - punto_1)
    magnitud = np.linalg.norm(normal)

    if magnitud == 0:
        raise ValueError("No se puede calcular la normal de una cara degenerada.")

    return normal / magnitud


# ------------------------------------------------------------
# 3. Calculo de iluminacion difusa tipo Lambert
# ------------------------------------------------------------

def calcular_iluminacion(vertices, cara, posicion_luz,
                         intensidad_luz=0.85, ambiente=0.20):
    """Calcula la componente difusa y la intensidad final de una cara."""

    normal = calcular_normal(vertices, cara)

    # Usar el centro de la cara como punto iluminado.
    punto_cara = np.mean(vertices[cara], axis=0)

    vector_luz = posicion_luz - punto_cara
    distancia = np.linalg.norm(vector_luz)

    if distancia == 0:
        raise ValueError("La fuente de luz no puede coincidir con el centro de una cara.")

    direccion_luz = vector_luz / distancia

    # El término difuso Lambert se limita a caras orientadas hacia la luz.
    difusa = max(0.0, float(np.dot(normal, direccion_luz)))

    # Atenuar ligeramente con la distancia y combinar ambiente + luz difusa.
    atenuacion = intensidad_luz / (1.0 + 0.04 * distancia * distancia)
    intensidad = ambiente + atenuacion * difusa

    return min(1.0, intensidad), difusa


# ------------------------------------------------------------
# 4. Aplicacion del sombreado al color base
# ------------------------------------------------------------

def aplicar_sombreado(color_base, intensidad):
    """Escala el color RGB base por la intensidad de iluminacion."""

    color = np.clip(np.asarray(color_base, dtype=float) * intensidad, 0.0, 1.0)
    return tuple(color)


# ------------------------------------------------------------
# 5. Dibujo del cubo iluminado
# ------------------------------------------------------------

def dibujar_cubo(ax, vertices, aristas, caras, nombres_caras,
                 colores_base, posicion_luz):
    """Dibuja las caras con sus colores calculados y las aristas."""

    poligonos = []
    colores_finales = []

    print("\nRESULTADOS DE ILUMINACION")
    print("-" * 62)
    print(f"{'Cara':<14} {'Difusa':>10} {'Intensidad':>13}")
    print("-" * 62)

    for indice, cara in enumerate(caras):
        intensidad, difusa = calcular_iluminacion(
            vertices,
            cara,
            posicion_luz,
            intensidad_luz=0.85,
            ambiente=0.20
        )

        color = aplicar_sombreado(colores_base[indice], intensidad)

        poligonos.append(vertices[cara])
        colores_finales.append(color)

        print(f"{nombres_caras[indice]:<14} {difusa:>10.3f} {intensidad:>13.3f}")

    print("-" * 62)

    # Agregar las superficies del cubo.
    coleccion = Poly3DCollection(
        poligonos,
        facecolors=colores_finales,
        edgecolors="black",
        linewidths=1.5,
        alpha=1.0
    )
    ax.add_collection3d(coleccion)

    # Dibujar las aristas para distinguir claramente la geometria.
    for inicio, fin in aristas:
        puntos = vertices[[inicio, fin]]
        ax.plot(
            puntos[:, 0],
            puntos[:, 1],
            puntos[:, 2],
            color="black",
            linewidth=1.5
        )

    # Mostrar la fuente puntual de luz.
    ax.scatter(
        posicion_luz[0],
        posicion_luz[1],
        posicion_luz[2],
        color="gold",
        edgecolors="black",
        marker="*",
        s=220,
        label="Fuente de luz"
    )

    # Dibujar una linea desde la luz hacia el centro del cubo.
    centro_cubo = np.mean(vertices, axis=0)
    ax.plot(
        [posicion_luz[0], centro_cubo[0]],
        [posicion_luz[1], centro_cubo[1]],
        [posicion_luz[2], centro_cubo[2]],
        color="orange",
        linestyle="--",
        linewidth=1.2,
        label="Direccion de la luz"
    )


# ------------------------------------------------------------
# 6. Programa principal
# ------------------------------------------------------------

def main():
    """Coordina la creacion, iluminacion y visualizacion del cubo."""

    vertices, aristas, caras, nombres_caras, colores_base = crear_cubo()

    # Posicion de la fuente de luz puntual.
    # Modifica estos valores para observar diferentes iluminaciones.
    posicion_luz = np.array([3.0, -4.0, 5.0])

    # Crear la figura tridimensional.
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")

    dibujar_cubo(
        ax,
        vertices,
        aristas,
        caras,
        nombres_caras,
        colores_base,
        posicion_luz
    )

    # Configuracion de los ejes y de la vista.
    ax.set_xlim(-1.0, 4.0)
    ax.set_ylim(-5.0, 2.0)
    ax.set_zlim(-1.0, 6.0)

    ax.set_box_aspect((1, 1, 1))
    ax.set_xlabel("Eje X")
    ax.set_ylabel("Eje Y")
    ax.set_zlabel("Eje Z")

    ax.set_title(
        "Practica 7: Aplicacion de color y fuente de luz\n"
        "Iluminacion difusa - Modelo Lambert",
        pad=22,
        fontsize=13
    )

    ax.view_init(elev=24, azim=-55)
    ax.legend(loc="upper left")

    plt.tight_layout()
    plt.show()

# Ejecutar el programa principal si este archivo es el principal.
main()