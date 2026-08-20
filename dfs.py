"""
dfs.py
-------
Búsqueda PRIMERO EN PROFUNDIDAD (DFS - Depth First Search).

Idea simple: bajamos por un camino hasta el fondo antes de probar otro.
Para eso usamos una PILA (LIFO) como frontera: sacamos siempre el último
nodo que agregamos, así seguimos "profundizando" por la misma rama.

Los nodos ya visitados los guardamos en una COLA (los "nodos estériles"
del enunciado: nodos que ya revisamos y no queremos volver a expandir).
"""

from arbol import Arbol
from estructuras_datos import Pila, Cola
from nodo import Nodo


def busqueda_profundidad(cuadricula, inicio, meta):
    Nodo.reiniciar_contador()
    arbol = Arbol(inicio)

    frontera = Pila()                 # nodos pendientes por expandir
    frontera.apilar(arbol.raiz)

    nodos_esteriles = Cola()          # posiciones ya visitadas (no generan nada nuevo)
    nodos_esteriles.encolar(inicio)

    soluciones = []                   # todos los caminos que llegaron a la meta
    pasos = 0

    while not frontera.esta_vacia():
        nodo_actual = frontera.desapilar()
        pasos += 1

        if nodo_actual.posicion == meta:
            soluciones.append(nodo_actual.reconstruir_camino())
            break

        vecinos = cuadricula.obtener_vecinos(nodo_actual.posicion)
        for vecino_pos in vecinos:
            if not nodos_esteriles.contiene(vecino_pos):
                nodos_esteriles.encolar(vecino_pos)               # lo marcamos como visitado
                nodo_hijo = arbol.crear_nodo(vecino_pos, nodo_actual)
                frontera.apilar(nodo_hijo)

    mejor_solucion = min(soluciones, key=len) if soluciones else None

    return {
        "nombre": "Primero en Profundidad (DFS)",
        "arbol": arbol,
        "soluciones": soluciones,
        "mejor_solucion": mejor_solucion,
        "pasos_hasta_objetivo": len(mejor_solucion) - 1 if mejor_solucion else 0,
        "nodos_generados": arbol.total_nodos(),
        "nodos_visitados": len(nodos_esteriles),
        "pasos": pasos,
        "complejidad_tiempo": "O(b^m)   b = factor de ramificacion (hasta 4), m = profundidad maxima",
        "complejidad_espacio": "O(b*m)   la pila solo guarda el camino actual y sus hermanos pendientes",
    }
