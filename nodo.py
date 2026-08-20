"""
nodo.py
--------
Aquí vive la clase Nodo, que es la pieza más pequeña del árbol.

Idea simple:
- Un Nodo representa UNA celda de la cuadrícula en UN momento de la búsqueda.
- Cada Nodo conoce a su padre (de dónde vino) y a sus hijos (a dónde puede ir).
- Como cada Nodo guarda sus hijos, el árbol queda armado "de verdad" en memoria
  (no es una simulación, es un árbol explícito que podemos dibujar).
"""


class Nodo:
    # Contador de clase: le da un número único (id) a cada nodo que se crea.
    # Sirve para identificar nodos fácilmente cuando dibujamos el árbol.
    contador_ids = 0

    def __init__(self, posicion, padre=None):
        self.id = Nodo.contador_ids
        Nodo.contador_ids += 1

        self.posicion = posicion   # tupla (fila, columna) en la cuadrícula
        self.padre = padre         # referencia al Nodo padre (None si es la raíz)
        self.hijos = []            # lista de Nodos hijos -> esto arma el árbol

        # La profundidad es simplemente "a cuántos pasos estoy de la raíz"
        self.profundidad = 0 if padre is None else padre.profundidad + 1

    def agregar_hijo(self, nodo_hijo):
        """Conecta un hijo a este nodo. Así el árbol crece."""
        self.hijos.append(nodo_hijo)

    def reconstruir_camino(self):
        """
        Sube desde este nodo hasta la raíz siguiendo los padres,
        y devuelve la lista de posiciones en el orden correcto (de inicio a este nodo).
        Esto es lo que usamos para mostrar "el camino solución".
        """
        camino = []
        actual = self
        while actual is not None:
            camino.append(actual.posicion)
            actual = actual.padre
        camino.reverse()
        return camino

    def __repr__(self):
        return f"Nodo(id={self.id}, pos={self.posicion}, profundidad={self.profundidad})"

    @staticmethod
    def reiniciar_contador():
        """Reinicia el contador de ids. Útil para que cada búsqueda empiece desde id=0."""
        Nodo.contador_ids = 0
