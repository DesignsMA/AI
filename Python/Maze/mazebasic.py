#@title Laberinto

import matplotlib.pyplot as plt
import numpy as np
from collections import deque

matriz = np.array([
    [0,1,0,1],
    [0,1,0,1],
    [0,0,0,0],
    [0,1,0,1]
])

inicio = (0,0)
meta = (3,2)

matriz_copia = np.copy(matriz)

plt.figure( figsize = (4,4) )
print(matriz_copia)
plt.imshow(matriz_copia, cmap='Reds', interpolation='nearest')
#plt.colorbar()
plt.axis("off")