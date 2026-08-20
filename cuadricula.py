"""
cuadricula.py
--------------
Aquí vive el "mundo" donde se mueven las búsquedas: una cuadrícula (grilla)
de 10 filas x 20 columnas.

Convención:
- 0 = celda libre (se puede pasar)
- 1 = obstáculo (no se puede pasar)
- Cada posición es una tupla (fila, columna)
"""


class Cuadricula:
    def __init__(self, filas=10, columnas=20, obstaculos=None):
        self.filas = filas
        self.columnas = columnas

        # Creamos una matriz de filas x columnas llena de ceros (todo libre)
        self.mapa = [[0 for _ in range(columnas)] for _ in range(filas)]

        # Si nos pasan una lista de obstáculos, los marcamos con 1
        if obstaculos:
            for (f, c) in obstaculos:
                self.mapa[f][c] = 1

    def es_valida(self, posicion):
        """Una posición es válida si está dentro de la cuadrícula y no es obstáculo."""
        f, c = posicion
        dentro_del_mapa = 0 <= f < self.filas and 0 <= c < self.columnas
        if not dentro_del_mapa:
            return False
        return self.mapa[f][c] == 0

    def obtener_vecinos(self, posicion):
        """
        Devuelve las posiciones vecinas válidas de una posición dada.
        Solo permitimos 4 movimientos: arriba, abajo, izquierda, derecha.
        """
        f, c = posicion
        movimientos = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # arriba, abajo, izq, der

        vecinos = []
        for df, dc in movimientos:
            nueva_pos = (f + df, c + dc)
            if self.es_valida(nueva_pos):
                vecinos.append(nueva_pos)
        return vecinos

    def imprimir(self, camino=None, inicio=None, meta=None):
        """
        Dibuja la cuadrícula en texto.
        I = inicio, M = meta, # = obstáculo, * = parte del camino solución, . = libre
        """
        camino = camino or []
        for f in range(self.filas):
            fila_texto = ""
            for c in range(self.columnas):
                pos = (f, c)
                if pos == inicio:
                    fila_texto += " I "
                elif pos == meta:
                    fila_texto += " M "
                elif self.mapa[f][c] == 1:
                    fila_texto += " # "
                elif pos in camino:
                    fila_texto += " * "
                else:
                    fila_texto += " . "
            print(fila_texto)
