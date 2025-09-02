import numpy as np
import skfuzzy as sk
import matplotlib.pyplot as plt

# Definiendo el arreglo de Numpy para la calidad de la propina
x_qual = np.linspace(0, 10, 100)  # Rango más fino
media = 5                         # Centro de la gaussiana
desviacion = 2                    # Dispersión ajustada
# Definiendo el arreglo de Numpy para las funciones de pertenencia gaussianas
qual_lo = sk.gaussmf(x_qual, media, desviacion)

plt.plot(x_qual, qual_lo, color='blue', linewidth=2, label='Baja calidad')
plt.title('Función de pertenencia gaussiana mejorada')
plt.xlabel('Calidad')
plt.ylabel('Pertenencia')
plt.legend()
plt.grid(True)
plt.show()