#@title Algoritmo A*

def A(lab, inicio, meta):
    fila,col = lab.shape # Agarra los numeros de filas y columnas
    visitados = set()
    padres = {inicio: None}
    mov = [(0,1),(0,-1),(1,0),(-1,0)] # (y,x)

    pasos = 0

    actual = inicio
    movimientos = {}
    recorridos = {inicio: 0}

    while True:
        visitados.add(actual)

        pasos += 1

        # clear_output(wait=True)
        # dibujo_lab(lab, actual, visitados)
        # time.sleep(0.05)

        if actual == meta:
            break

        y,x = actual

        for dy,dx in mov:
            ny,nx = y+dy, x+dx
            if 0 <= ny < fila and 0 <= nx < col: # Debe estar dentro del laberinto
                if lab[ny][nx] == 0 and (ny,nx) not in visitados:
                    padres[(ny,nx)] = (y,x)
                    recorridos[(ny,nx)] = recorridos.get(actual, 0) + 1

                    co = abs(ny-meta[0])
                    ca = abs(nx-meta[1])

                    # movimientos[(ny,nx)] = np.sqrt((co**2) + (ca**2)) + recorridos[(ny,nx)]
                    movimientos[(ny,nx)] = co + ca + recorridos[(ny,nx)] # Esto es mas rapido

        for movido in sorted(movimientos, key=movimientos.get):
            if movido in visitados:
                del movimientos[movido]
                continue
            if movido not in visitados:
                actual = movido
                del movimientos[movido]
                break

    camino = []
    nodo = meta # Buscamos el camino desde los padres de la meta
    while nodo is not None:
        camino.append(nodo)
        nodo = padres[nodo]
    camino.reverse() # Volteamos el arreglo para que no este invertido

    clear_output()
    dibujo_lab(lab, camino=camino)

    return camino, pasos, len(camino)

camino, pasos, nodos = A(lab, inicio, meta)

print("Camino a seguir: ", camino)
print("Pasos: ", pasos)
print("Nodos: ", nodos)