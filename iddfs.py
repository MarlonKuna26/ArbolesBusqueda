"""
iddfs.py
---------
Búsqueda por PROFUNDIDAD ITERATIVA (IDDFS - Iterative Deepening DFS).

Idea simple: es una mezcla de DFS y BFS.
- Hacemos una búsqueda en profundidad (con Pila), pero le ponemos un
  "límite" de qué tan profundo puede bajar.
- Si no encontramos la meta, subimos el límite en 1 y repetimos TODO
  desde cero.
- Así conseguimos lo bueno de BFS (encontrar el camino más corto)
  gastando la memoria de DFS (mucho menos que BFS).

Cada intento (cada límite) arma su propio árbol explícito. Al final nos
quedamos con el árbol del intento donde SÍ se encontró la meta.
"""

from arbol import Arbol
from estructuras_datos import Pila, Cola
from nodo import Nodo


def _busqueda_con_limite(cuadricula, inicio, meta, limite):
    """Un solo intento de DFS, pero que no baja más allá de 'limite' de profundidad."""
    Nodo.reiniciar_contador()
    arbol = Arbol(inicio)

    frontera = Pila()
    frontera.apilar(arbol.raiz)

    nodos_esteriles = Cola()
    nodos_esteriles.encolar(inicio)

    soluciones = []
    pasos = 0

    while not frontera.esta_vacia():
        nodo_actual = frontera.desapilar()
        pasos += 1

        if nodo_actual.posicion == meta:
            soluciones.append(nodo_actual.reconstruir_camino())
            break

        if nodo_actual.profundidad >= limite:
            continue  # no seguimos bajando por esta rama, llegamos al limite

        vecinos = cuadricula.obtener_vecinos(nodo_actual.posicion)
        for vecino_pos in vecinos:
            if not nodos_esteriles.contiene(vecino_pos):
                nodos_esteriles.encolar(vecino_pos)
                nodo_hijo = arbol.crear_nodo(vecino_pos, nodo_actual)
                frontera.apilar(nodo_hijo)

    return arbol, soluciones, len(nodos_esteriles), pasos


def busqueda_profundidad_iterativa(cuadricula, inicio, meta, limite_maximo=200):
    total_nodos_generados_todos_intentos = 0
    total_pasos_todos_intentos = 0

    for limite in range(0, limite_maximo + 1):
        arbol, soluciones, visitados, pasos = _busqueda_con_limite(cuadricula, inicio, meta, limite)
        total_nodos_generados_todos_intentos += arbol.total_nodos()
        total_pasos_todos_intentos += pasos

        if soluciones:
            mejor_solucion = min(soluciones, key=len)
            return {
                "nombre": "Profundidad Iterativa (IDDFS)",
                "arbol": arbol,  # árbol del intento donde se encontró la solución
                "soluciones": soluciones,
                "mejor_solucion": mejor_solucion,
                "pasos_hasta_objetivo": len(mejor_solucion) - 1 if mejor_solucion else 0,
                "nodos_generados": total_nodos_generados_todos_intentos,
                "nodos_visitados": visitados,
                "pasos": total_pasos_todos_intentos,
                "limite_final_usado": limite,
                "complejidad_tiempo": "O(b^d)   se repite DFS por cada limite hasta d, pero el ultimo nivel domina",
                "complejidad_espacio": "O(b*d)   igual que DFS, solo guarda un camino a la vez",
            }

    # Si llegamos aqui, no se encontro solucion dentro del limite_maximo
    return {
        "nombre": "Profundidad Iterativa (IDDFS)",
        "arbol": arbol,
        "soluciones": [],
        "mejor_solucion": None,
        "pasos_hasta_objetivo": 0,
        "nodos_generados": total_nodos_generados_todos_intentos,
        "nodos_visitados": visitados,
        "pasos": total_pasos_todos_intentos,
        "limite_final_usado": limite_maximo,
        "complejidad_tiempo": "O(b^d)",
        "complejidad_espacio": "O(b*d)",
    }
