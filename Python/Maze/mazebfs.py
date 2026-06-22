#@title Laberinto por BFS
import matplotlib.pyplot as plt
import numpy as np
import time
from IPython.display import clear_output
from collections import deque

def bfs(lab, inicio, meta):
  #recuperar limites x y y de matriz lab (laberinto)
  fila, col = lab.shape #adapta de forma automatica los limites del laberinto
  cola = deque([inicio])
  visitados = set([inicio])
  padres = {inicio: None}
  mov = [(0,1), (0,-1), (1,0), (-1,0)] # primer elemento indica arriba/abajo

  while cola:
    actual = cola.popleft()
    clear_output(wait=True)
    dibujo_lab(lab, actual, visitados)
    time.sleep(0.5)

    # Revisar vecinos en un espacio 2d de un punto en el espacio
    x,y = actual
    for dx, dy in mov:
      nx, ny = x+dx, y+dy # coordenadas alrededor del nodo actual

      # aplicar los movimientos que sí sean permitidos
      if 0<=nx < fila and 0<=ny < col:

        if lab[nx][ny] == 0 and (nx,ny) not in visitados:

          visitados.add((nx,ny))
          padres[(nx,ny)] = (x,y)
          cola.append((nx,ny))

  camino = []
  nodo = meta
  while nodo  is not None:
    camino.append(nodo)
    nodo = padres[nodo]

  camino.reverse()

  clear_output()
  dibujo_lab(lab, camino=camino)
  return camino

bfs(lab, inicio, meta)