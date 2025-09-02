import numpy as np
import skfuzzy as sk
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.arange(0, 11, 1)
# Definiendo el arreglo de Numpy para las funciones de pertenencia trapezoidales
qual_lo = sk.trapmf(x_qual, [0, 2, 7, 10])

plt.plot(x_qual, qual_lo, label='Baja calidad')
plt.title('Función de pertenencia trapezoidal')
plt.xlabel('Calidad')
plt.ylabel('Pertenencia')
plt.legend()
plt.grid(True)
plt.show()