"""
estructuras_datos.py
---------------------
Aquí implementamos, de forma simple y manual (sin librerías), las dos
estructuras de datos que necesitamos:

1) Cola (FIFO - First In, First Out): el primero que entra es el primero que sale.
   - La usamos como "frontera" en Búsqueda en Anchura (BFS).
   - La usamos TAMBIÉN para guardar los nodos ya visitados/expandidos
     (lo que el enunciado llama "nodos estériles": nodos que ya
     revisamos y que ya no nos van a dar caminos nuevos).

2) Pila (LIFO - Last In, First Out): el último que entra es el primero que sale.
   - La usamos como "frontera" en Búsqueda en Profundidad (DFS).

Ambas están hechas sobre una lista de Python, pero con métodos propios
para que quede claro qué operación estamos haciendo en cada momento.
"""


class Cola:
    """Estructura FIFO: encolar agrega al final, desencolar saca del inicio."""

    def __init__(self):
        self.elementos = []

    def esta_vacia(self):
        return len(self.elementos) == 0

    def encolar(self, elemento):
        self.elementos.append(elemento)

    def desencolar(self):
        if self.esta_vacia():
            return None
        return self.elementos.pop(0)  # saca el primero que entró

    def contiene(self, valor):
        return valor in self.elementos

    def __len__(self):
        return len(self.elementos)

    def __repr__(self):
        return f"Cola({self.elementos})"


class Pila:
    """Estructura LIFO: apilar agrega al final, desapilar saca del final."""

    def __init__(self):
        self.elementos = []

    def esta_vacia(self):
        return len(self.elementos) == 0

    def apilar(self, elemento):
        self.elementos.append(elemento)

    def desapilar(self):
        if self.esta_vacia():
            return None
        return self.elementos.pop()  # saca el último que entró

    def contiene(self, valor):
        return valor in self.elementos

    def __len__(self):
        return len(self.elementos)

    def __repr__(self):
        return f"Pila({self.elementos})"
