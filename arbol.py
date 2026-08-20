"""
arbol.py
---------
Aquí vive la clase Arbol, que envuelve a los Nodos y nos deja:
1) Tener el árbol EXPLÍCITO (la raíz conoce a sus hijos, sus hijos a sus
   propios hijos, y así sucesivamente).
2) Guardar una lista plana con TODOS los nodos creados, para poder
   contar cuántos nodos generó cada búsqueda.
3) Dibujar el árbol en la consola o guardarlo en un archivo de texto.
"""

import io
import sys

from nodo import Nodo


class Arbol:
    def __init__(self, posicion_inicial):
        # La raíz del árbol es la posición donde empieza la búsqueda
        self.raiz = Nodo(posicion_inicial, padre=None)
        self.todos_los_nodos = [self.raiz]

    def crear_nodo(self, posicion, nodo_padre):
        """Crea un nodo nuevo, lo conecta a su padre y lo agrega al árbol."""
        nuevo_nodo = Nodo(posicion, padre=nodo_padre)
        nodo_padre.agregar_hijo(nuevo_nodo)
        self.todos_los_nodos.append(nuevo_nodo)
        return nuevo_nodo

    def total_nodos(self):
        """Cuántos nodos tiene el árbol completo (esto es útil para la complejidad en espacio)."""
        return len(self.todos_los_nodos)

    def dibujar(self, nodo=None, prefijo=""):
        """
        Imprime el árbol en la consola con indentación, parecido a como
        se ve un árbol de carpetas en la terminal.
        """
        if nodo is None:
            nodo = self.raiz
            print(f"{nodo.posicion}  (id={nodo.id})  <- RAIZ")

        cantidad_hijos = len(nodo.hijos)
        for i, hijo in enumerate(nodo.hijos):
            es_el_ultimo = (i == cantidad_hijos - 1)
            conector = "\u2514\u2500\u2500 " if es_el_ultimo else "\u251c\u2500\u2500 "
            print(prefijo + conector + f"{hijo.posicion} (id={hijo.id}, prof={hijo.profundidad})")

            nuevo_prefijo = prefijo + ("    " if es_el_ultimo else "\u2502   ")
            self.dibujar(hijo, nuevo_prefijo)

    def guardar_dibujo_en_archivo(self, ruta_archivo, titulo=""):
        """
        Guarda el dibujo del árbol en un archivo .txt.
        Truco simple: "capturamos" lo que imprime dibujar() y lo escribimos en el archivo.
        """
        buffer_temporal = io.StringIO()
        salida_original = sys.stdout
        sys.stdout = buffer_temporal
        try:
            if titulo:
                print(titulo)
                print("=" * len(titulo))
            self.dibujar()
        finally:
            sys.stdout = salida_original

        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            archivo.write(buffer_temporal.getvalue())
