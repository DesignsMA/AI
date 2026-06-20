# Conceptos | Problemas de busqueda
Involucran un agente al cual le es dado un estado inicial y un estado meta, retorna la solucion de como llegar del primero al ultimo.
* **Agent**:
  >Parte *"pensante"* de un programa, *entidad* que percibe su entorno y actúa sobre el
* **State**:
  >Configuración de un agente en su entorno, en un puzzle, un estado sera cualquiera donde todas las piezas sean acomodadadas,
  >
  >* **Initial State**:
     > Estado donde comienza el algoritmo de busqueda
* **Actions**:
  >Decisiones que pueden hacerde en un estado.
  >Definidas como una función que al recibir *s* como entrada, Actions(*s*) retorna como salida el conjunto e acciones que se deben ejecutar en el estado *s* 
* **Transition Model**:
  >Descripcion del estado resultante de cualquier accion aplicable en cualquier estado.
  >state *s* | action *a*, Results(*s,a*) retorna
  >el estado resultante de realizar la accion *a* en *s*
* **State Space**:
  >Conjunto de todos los estados alcanzables desde el estado inicial por medio de cualquier secuencia de acciones 
  >Puede ser visualizado como un grafo *dirigido* con estados como nodos y acciones como flechas entre nodos
* **Goal Test**:
  >Condicion que determina si cualquier estado dado es el estado meta.
* **Path Cost**:
  >Un costo numerico asociado con cualquier ruta dada.

**Solución Optima**: Aquella que tenga el menor costo de ruta entre todas las soluciones

# Estructuras de datos |  Problemas de busqueda
* **Node**:
  >Contiene los siguientes datos:
  >* *Un estado*
  >* *Su *Nodo padre* a través del cual el nodo actual fue generado
  >* La *accion* aplicada para llegar del  estado del padre al actual
  >* El *costo de ruta* del estado inicial a este nodo

# Mecanismos de busqueda | Problemas de busqueda
* **Frontier**:
  >Mecanismo que "administra" los nodos, empieza de un estado inicial y un conjunto vacio de items explorados, repite estas acciones hasta llegar a una solucion:
  >Repetir: 
  >1. Si el *frontier* esta vacio,
  >     * *Parar.*: No hay solución al problema.
  >2. Remover el nodo del *frontier*. Este es el nodo a ser considerado
  >3. Si el nodo contiene el estado meta,
  >     * Retornar la solución *Parar.*.
  >   Sino,
  >   * Expandir el nodo (encontrar todos los nuevos nodos que pueden ser alcanzados desde el nodo actual), y añadir los nodos resultantes al *frontier*.
  >   * Añadir el nodo actual al conjunto explorado

# Algoritmos | Problemas de busqueda
* **DFS | Depth First Search** | Implements Stack:
  >Descripción general:
  >Algoritmo de recorrido de grafo donde se *empieza de un nodo origen, se añaden sus adjuntos a una pila y se marca como visitado, de la pila se ira sacando el siguiente nodo a atravesar, el resultado sera el orden en que se atravesaron los nodos no repetidos.
  >Este algoritmo recorre una direccion por completo antes de ir a otra.
  >Pros:
  >* Algoritmo más rápido si tiene *suerte* y  siempre elige el  camino adecuado a la solución (por probabilidad).
  >Cons:
  >* Posible que encuentra  una solucion no optima
  >* En el peor caso, el algoritmo explorara cada camino posible antes de encontrar una solucion tomando el mayor  tiempo posible antes de alcanzar la solucion 
```
# Define the function that removes a node from the frontier and returns it.
def remove(self):
	  # Terminate the search if the frontier is empty, because this means that there is no solution.
    if self.empty():
        raise Exception("empty frontier")
    else:
    	  # Save the last item in the list (which is the newest node added)
        node = self.frontier[-1]
        # Save all the items on the list besides the last node (i.e. removing the last node)
        self.frontier = self.frontier[:-1]
        return node
```
* **BFS | Breadth First Search** | Implements Queue:
  >Descripción general:
  >Algoritmo de recorrido de grafo donde *se empieza en un nodo, explora todos sus vertices adjuntos y viaja por cada nivel de vertices usando una cola (los nodos a explorar  se colocan en una cola, se visita uno por uno, usamos un arreglo booleano de visitados para evitar ciclos)* 
  >Pros:
  >* Se garantiza que encuentra la solución optima.
  >Cons:
  >* Garantiza que tomara mas tiempo que el minimo para ejecutar
  >* En el peor caso, tomara el mayor tiempo posible en ejecutar
```
# Define the function that removes a node from the frontier and returns it.
def remove(self):
	  # Terminate the search if the frontier is empty, because this means that there is no solution.
    if self.empty():
        raise Exception("empty frontier")
    else:
        # Save the oldest item on the list (which was the first one to be added)
        node = self.frontier[0]
        # Save all the items on the list besides the first one (i.e. removing the first node)
        self.frontier = self.frontier[1:]
        return node
``` 