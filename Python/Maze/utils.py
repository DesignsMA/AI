 #@title Laberinto global y utilidades
import numpy as np

lab = np.array([
    [0,1,0,0,0,0,1,0,0,0],
    [0,1,0,1,1,0,1,0,1,0],
    [0,0,0,1,0,0,0,0,1,0],
    [1,1,0,1,0,1,1,0,1,0],
    [0,0,0,0,0,1,0,0,0,0],
    [0,1,1,1,0,1,0,1,1,0],
    [0,0,0,1,0,0,0,1,0,0],
    [1,1,0,1,1,1,0,1,0,1],
    [0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,0],
    [0,0,0,0,0,0,0,0,0,0]

])
inicio = (0,0)
meta = (0,5)

lab = np.array([
[0,0,0,0,0,0],
[0,1,0,0,0,0],
[0,1,0,0,0,0],
[0,1,0,0,0,0],
[0,1,1,1,1,0],
[0,0,0,0,0,0]])

def dibujo_lab(lab, agente = None, visitados = None, camino = None):
  img = np.copy(lab).astype('float')  # Generar una copia del laberinto

  if visitados:
    for (x,y) in visitados:
      img[x][y] = 0.5  # Cada vez que identifique que fue visitado lo va a pintar

  if camino:
    for(x,y) in camino:
      img[x][y] = 0.8  # Actualiza cuando encuentra el camino final

  # Pintar el inicio y el final
  img[inicio[0], inicio[1]] = 0.3
  img[meta[0], meta[1]] = 0.7

  plt.figure(figsize=(5,5))
  plt.imshow(img, cmap='Oranges')
  plt.axis('off')
  plt.show()

  __all__ = ['dibujo_lab',  'inicio', 'meta', 'lab']