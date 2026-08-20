"""
bidireccional.py
------------------
Búsqueda BIDIRECCIONAL.

Idea simple: en lugar de buscar solo desde el inicio hacia la meta,
lanzamos DOS búsquedas en anchura (BFS) al mismo tiempo:
  - Un árbol que crece desde el INICIO hacia adelante.
  - Un árbol que crece desde la META hacia atrás.

Cada una usa su propia COLA como frontera (igual que BFS) y su propia
COLA de nodos estériles (visitados). Se van turnando: un paso el árbol
del inicio, un paso el árbol de la meta.

Cuando una posición aparece visitada en AMBOS lados, significa que los
dos árboles se "tocaron" en el medio. Ahí unimos el camino del lado
inicio + el camino del lado meta (invertido) y esa es la solución.

Esto es más rápido porque, en vez de explorar todo un círculo grande
desde el inicio, exploramos dos círculos más chicos que se encuentran
a mitad de camino.
"""

from arbol import Arbol
from estructuras_datos import Cola
from nodo import Nodo


def busqueda_bidireccional(cuadricula, inicio, meta):
    Nodo.reiniciar_contador()

    arbol_desde_inicio = Arbol(inicio)
    arbol_desde_meta = Arbol(meta)

    frontera_inicio = Cola()
    frontera_inicio.encolar(arbol_desde_inicio.raiz)

    frontera_meta = Cola()
    frontera_meta.encolar(arbol_desde_meta.raiz)

    # Cola de nodos estériles (visitados) de cada lado
    visitados_inicio = Cola()
    visitados_inicio.encolar(inicio)

    visitados_meta = Cola()
    visitados_meta.encolar(meta)

    # Diccionarios simples para encontrar el nodo a partir de su posicion
    # (necesario para reconstruir el camino cuando los arboles se encuentran)
    posicion_a_nodo_inicio = {inicio: arbol_desde_inicio.raiz}
    posicion_a_nodo_meta = {meta: arbol_desde_meta.raiz}

    pasos = 0
    punto_de_encuentro = None

    def expandir_un_nivel(frontera, arbol, visitados, posicion_a_nodo, otro_visitados):
        """Expande TODOS los nodos que hay actualmente en la frontera (un nivel completo de BFS)."""
        nonlocal pasos
        cantidad_en_este_nivel = len(frontera)
        for _ in range(cantidad_en_este_nivel):
            nodo_actual = frontera.desencolar()
            pasos += 1

            # Si la posicion actual ya fue visitada por el otro lado, nos encontramos
            if otro_visitados.contiene(nodo_actual.posicion):
                return nodo_actual.posicion

            vecinos = cuadricula.obtener_vecinos(nodo_actual.posicion)
            for vecino_pos in vecinos:
                if not visitados.contiene(vecino_pos):
                    visitados.encolar(vecino_pos)
                    nodo_hijo = arbol.crear_nodo(vecino_pos, nodo_actual)
                    posicion_a_nodo[vecino_pos] = nodo_hijo
                    frontera.encolar(nodo_hijo)

                    # revisamos tambien aqui por si el encuentro pasa al generar el hijo
                    if otro_visitados.contiene(vecino_pos):
                        return vecino_pos
        return None

    # Vamos alternando lado inicio / lado meta hasta que se encuentren
    while not frontera_inicio.esta_vacia() and not frontera_meta.esta_vacia():
        punto_de_encuentro = expandir_un_nivel(
            frontera_inicio, arbol_desde_inicio, visitados_inicio,
            posicion_a_nodo_inicio, visitados_meta
        )
        if punto_de_encuentro:
            break

        punto_de_encuentro = expandir_un_nivel(
            frontera_meta, arbol_desde_meta, visitados_meta,
            posicion_a_nodo_meta, visitados_inicio
        )
        if punto_de_encuentro:
            break

    soluciones = []
    mejor_solucion = None

    if punto_de_encuentro:
        # Puede que el punto de encuentro solo se haya generado en un lado.
        # Si no esta en el diccionario de un lado, usamos el vecino mas cercano ya conocido.
        nodo_inicio_lado = posicion_a_nodo_inicio.get(punto_de_encuentro)
        nodo_meta_lado = posicion_a_nodo_meta.get(punto_de_encuentro)

        if nodo_inicio_lado and nodo_meta_lado:
            camino_desde_inicio = nodo_inicio_lado.reconstruir_camino()
            camino_desde_meta = nodo_meta_lado.reconstruir_camino()
            camino_desde_meta.reverse()
            # Unimos los dos caminos sin repetir el punto de encuentro
            camino_completo = camino_desde_inicio + camino_desde_meta[1:]
            soluciones.append(camino_completo)
            mejor_solucion = camino_completo

    return {
        "nombre": "Bidireccional",
        "arbol": arbol_desde_inicio,        # árbol principal para dibujar
        "arbol_secundario": arbol_desde_meta,  # el árbol que crece desde la meta
        "soluciones": soluciones,
        "mejor_solucion": mejor_solucion,
        "pasos_hasta_objetivo": len(mejor_solucion) - 1 if mejor_solucion else 0,
        "nodos_generados": arbol_desde_inicio.total_nodos() + arbol_desde_meta.total_nodos(),
        "nodos_visitados": len(visitados_inicio) + len(visitados_meta),
        "pasos": pasos,
        "complejidad_tiempo": "O(b^(d/2))   cada lado solo necesita llegar a la mitad del camino",
        "complejidad_espacio": "O(b^(d/2))   se guardan los dos frentes de busqueda, cada uno hasta d/2",
    }
