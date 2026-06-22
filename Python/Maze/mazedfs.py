
#@title Profundidad laberinto
import matplotlib.pyplot as plt
import numpy as np
import time
from IPython.display import clear_output
from collections import deque

def dfs(lab, inicio, meta):
    fila, col = lab.shape  # Limites de fila y columna
    visitados = set()  # En una inicio esta vacio
    padres = {inicio: None}
    mov = [(0,1), (0,-1), (1,0), (-1,0)]  # Movimientos permitidos

    flag = False;  # Bandera para saber si ya encontro la meta

    def dfs_recursivo(actual):
        nonlocal flag
        if flag == True:  # La bandera verifica si hemos encontrado la meta
            return
        visitados.add(actual)  # Colocando el siguiente nodo en cada recursividad
        clear_output(wait = True)  # Graficar el mapa
        dibujo_lab(lab, actual, visitados)
        time.sleep(0.5)

        # Verifica si el nodo actual corresponde a la meta
        # Caso ser cierto, activa la bandera flag
        if actual == meta:
            flag = True
            return

        x,y = actual  # Toma el valor de la coordenada
        for dx,dy in mov:
            nx,ny = x+dx, y+dy  # Coordenadas alrededor del nodo actual

            if 0 <= nx < fila and 0 <= ny < col:  # No sobrepasar filas y columnas
                if lab[nx][ny] == 0 and (nx,ny) not in visitados:  # No paredes y espacio vacio
                    padres[(nx,ny)] = (x,y)  # Guardar el padre del nuevo nodo
                    dfs_recursivo((nx,ny))  # Se analiza el nodo hijo

    dfs_recursivo(inicio)  # Buscar, buscar hasta encontrar
    camino = [] # Trazar el camino final del laberinto
    nodo = meta  # Agregar como primero nodo meta
    while nodo is not None:
        camino.append(nodo)
        nodo = padres[nodo]
    camino.reverse()

    clear_output()
    dibujo_lab(lab, camino = camino)
    return camino

print('Algoritmo de búsqueda por profundidad')
camino = dfs(lab, inicio, meta)
print(camino)