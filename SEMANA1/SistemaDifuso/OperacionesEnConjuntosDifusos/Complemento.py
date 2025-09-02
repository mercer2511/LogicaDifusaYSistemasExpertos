import skfuzzy as sk
import numpy as np
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.arange(0, 11, 1)
# Definiendo dos funciones de pertenencia triangulares
qual_lo = sk.trimf(x_qual, [0, 0, 5])
qual_md = sk.trimf(x_qual, [0, 5, 10])

# Calculando el complemento (NOT difuso) de 'qual_lo'
complemento_lo = sk.fuzzy_not(qual_lo)

# Visualizando la función original y su complemento
plt.plot(x_qual, qual_lo, color='blue', linewidth=2, alpha=0.7, label='Baja calidad')
plt.plot(x_qual, complemento_lo, color='red', linewidth=3, linestyle='--', label='Complemento baja calidad')
plt.title('Operación de complemento en conjuntos difusos')
plt.xlabel('Calidad')
plt.ylabel('Pertenencia')
plt.legend()
plt.grid(True)
plt.show()