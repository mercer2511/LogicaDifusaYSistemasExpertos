import numpy as np
import skfuzzy as sk
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.linspace(0, 10, 100)  # Rango más fino
b = 1.5                           # Pendiente (más pronunciada)
c = 5                             # Centro de la transición
# Definiendo el arreglo de Numpy para las funciones de pertenencia sigmoidal
qual_lo = sk.sigmf(x_qual, c, b)

plt.plot(x_qual, qual_lo, color='purple', linewidth=2, label='Baja calidad')
plt.title('Función de pertenencia sigmoidal mejorada')
plt.xlabel('Calidad')
plt.ylabel('Pertenencia')
plt.legend()
plt.grid(True)
plt.show()