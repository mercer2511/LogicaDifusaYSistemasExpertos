import numpy as np
import skfuzzy as sk
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.linspace(0, 10, 100)  # Rango más fino
a = 2      # Controla el ancho
b = 4      # Controla la pendiente
c = 5      # Centro de la campana
# Definiendo el arreglo de Numpy para las funciones de pertenencia campana generalizada
qual_lo = sk.gbellmf(x_qual, a, b, c)

plt.plot(x_qual, qual_lo, color='green', linewidth=2, label='Baja calidad')
plt.title('Función de pertenencia campana generalizada mejorada')
plt.xlabel('Calidad')
plt.ylabel('Pertenencia')
plt.legend()
plt.grid(True)
plt.show()