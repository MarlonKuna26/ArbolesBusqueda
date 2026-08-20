"""
bfs.py
-------
Búsqueda PRIMERO EN ANCHURA (BFS - Breadth First Search).

Idea simple: revisamos todos los nodos de un mismo "nivel" (misma
distancia desde el inicio) antes de pasar al siguiente nivel.
Para eso usamos una COLA (FIFO) como frontera: sacamos siempre el
primer nodo que entró, así avanzamos nivel por nivel.

Como BFS revisa nivel por nivel, la PRIMERA vez que llega a la meta
ya es el camino más corto (óptimo en número de pasos).

Los nodos ya visitados se guardan en otra COLA (nodos estériles).
"""

from arbol import Arbol
from estructuras_datos import Cola
from nodo import Nodo


def busqueda_anchura(cuadricula, inicio, meta):
    Nodo.reiniciar_contador()
    arbol = Arbol(inicio)

    frontera = Cola()                 # nodos pendientes por expandir
    frontera.encolar(arbol.raiz)

    nodos_esteriles = Cola()          # posiciones ya visitadas
    nodos_esteriles.encolar(inicio)

    soluciones = []
    pasos = 0

    while not frontera.esta_vacia():
        nodo_actual = frontera.desencolar()
        pasos += 1

        if nodo_actual.posicion == meta:
            soluciones.append(nodo_actual.reconstruir_camino())
            break

        vecinos = cuadricula.obtener_vecinos(nodo_actual.posicion)
        for vecino_pos in vecinos:
            if not nodos_esteriles.contiene(vecino_pos):
                nodos_esteriles.encolar(vecino_pos)
                nodo_hijo = arbol.crear_nodo(vecino_pos, nodo_actual)
                frontera.encolar(nodo_hijo)

    # En BFS la primera solución encontrada ya es la mas corta,
    # pero igual buscamos la mas corta de todas por seguridad.
    mejor_solucion = min(soluciones, key=len) if soluciones else None

    return {
        "nombre": "Primero en Anchura (BFS)",
        "arbol": arbol,
        "soluciones": soluciones,
        "mejor_solucion": mejor_solucion,
        "pasos_hasta_objetivo": len(mejor_solucion) - 1 if mejor_solucion else 0,
        "nodos_generados": arbol.total_nodos(),
        "nodos_visitados": len(nodos_esteriles),
        "pasos": pasos,
        "complejidad_tiempo": "O(b^d)   b = factor de ramificacion, d = profundidad de la solucion",
        "complejidad_espacio": "O(b^d)   la cola llega a guardar un nivel entero del arbol",
    }
