from graph import grafo
from collections import deque

def bfs(grafo, inicio, fin): # inicio = "A"
  visitados = []
  cola = deque([inicio])

  padres = {inicio: None}

  while cola:
    nodo = cola.popleft() # Asigna 'A' a nodo y borra 'A' de cola
    visitados.append(nodo) # A como nodo conocido (append agrega a A)

    if nodo == fin:
      break
    for vecino in grafo[nodo]: # Checa 'B', 'C', 'D'
      if vecino not in visitados and vecino not in cola:
        padres[vecino] = nodo # Vecino es 'B', 'C', 'D' para las iteraciones
        print(padres, "\n")
        cola.append(vecino) # Agregamos 'B', 'C', 'D' para checarlos
        print(cola, "\n")

  camino = []
  actual = fin
  while actual is not None: # Busca el inicio del grafo empezando por el final en este ciclo
    camino.append(actual)
    actual = padres[actual]

  camino.reverse()
  return camino, visitados

camino, visitas = bfs(grafo, 'A', 'F')
print("Camino: ", camino)
print("Visitas: ", visitas)