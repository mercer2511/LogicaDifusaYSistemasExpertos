import skfuzzy as sk
import numpy as np
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.arange(0, 11, 1)
# Definiendo dos funciones de pertenencia triangulares
qual_lo = sk.trimf(x_qual, [0, 0, 5])
qual_md = sk.trimf(x_qual, [0, 5, 10])

# Calculando la intersección (mínimo) entre dos conjuntos difusos
interseccion_lo_md = np.fmin(qual_lo, qual_md)

# Visualizando los conjuntos y su intersección mejorada
plt.plot(x_qual, qual_lo, color='blue', linewidth=2, alpha=0.7, label='Baja calidad')
plt.plot(x_qual, qual_md, color='green', linewidth=2, alpha=0.7, label='Calidad media')
plt.plot(x_qual, interseccion_lo_md, color='red', linewidth=3, linestyle='--', label='Intersección baja/media')
plt.title('Operación de intersección entre conjuntos difusos')
plt.xlabel('Calidad')
plt.ylabel('Pertenencia')
plt.legend()
plt.grid(True)
plt.show()