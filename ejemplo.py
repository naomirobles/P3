import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from scipy.optimize import minimize

# Definir la función
def f(xy):
    x, y = xy
    return x**2 + y**2 + 25 * (np.sin(x) + np.sin(y))

# Crear una malla de puntos para la visualización
x = np.linspace(-4, 4, 100)
y = np.linspace(-4, 4, 100)
X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2 + 25 * (np.sin(X) + np.sin(Y))

# Encontrar el mínimo usando scipy.optimize
resultado = minimize(f, [-1.5, -1.5], method='BFGS')
x_min, y_min = resultado.x
z_min = resultado.fun

print(f"Punto mínimo encontrado en: x = {x_min:.4f}, y = {y_min:.4f}")
print(f"Valor mínimo de la función: z = {z_min:.4f}")

# Crear la figura
fig = plt.figure(figsize=(12, 5))

# Gráfico 3D
ax1 = fig.add_subplot(121, projection='3d')
surf = ax1.plot_surface(X, Y, Z, cmap=cm.viridis, alpha=0.8)
ax1.scatter([x_min], [y_min], [z_min], color='red', s=50, marker='o')
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
ax1.set_zlabel('Z')
ax1.set_title('Superficie 3D: $x^2 + y^2 + 25(sen(x) + sen(y))$')

# Gráfico de contorno
ax2 = fig.add_subplot(122)
contour = ax2.contourf(X, Y, Z, 50, cmap=cm.viridis)
ax2.scatter([x_min], [y_min], color='red', s=50, marker='o')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_title('Mapa de contorno con punto mínimo')
plt.colorbar(contour, ax=ax2)

# Añadir texto con las coordenadas del mínimo
ax2.annotate(f'Mínimo: ({x_min:.4f}, {y_min:.4f})', 
             xy=(x_min, y_min), xytext=(x_min+0.5, y_min+0.5),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5))

plt.tight_layout()
plt.show()