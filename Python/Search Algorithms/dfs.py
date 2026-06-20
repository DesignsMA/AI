from graph import grafo

def dfs(grafo, inicio, fin, visitados = None, orden = None):
  if visitados is None:
    visitados = set()

  if orden is None:
    orden = [] # Lista ordenada de nodos

  visitados.add(inicio)
  orden.append(inicio)

  if inicio == fin:
    return [inicio], orden

  for vecino in grafo[inicio]:

    if vecino not in visitados: # funcion recursiva verificar hijos

      camino, orden = dfs(grafo, vecino, fin, visitados, orden) # empieza la recursividad

    if camino:
      return [inicio] + camino, orden

  return None, orden

camino, visitas = dfs(grafo, 'A', 'F')
print("Camino: ", camino)
print("Visitas: ", visitas)


