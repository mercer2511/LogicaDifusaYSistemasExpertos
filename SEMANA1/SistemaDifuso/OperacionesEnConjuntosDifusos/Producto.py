import skfuzzy as sk
import numpy as np
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.arange(0, 11, 1)
# Definiendo tres funciones de pertenencia triangulares
qual_lo = sk.trimf(x_qual, [0, 0, 5])
qual_md = sk.trimf(x_qual, [5, 10, 10])

# Calculando el producto cartesiano difuso
producto_cartesiano = sk.cartprod(qual_lo, qual_md)

# Visualizando el producto cartesiano como un mapa de calor
plt.imshow(producto_cartesiano, origin='lower', cmap='viridis',
           extent=[0, 10, 0, 10], aspect='auto')
plt.colorbar(label='Grado de pertenencia')
plt.xlabel('Baja calidad')
plt.ylabel('Media calidad')
plt.title('Producto cartesiano difuso')
plt.show()