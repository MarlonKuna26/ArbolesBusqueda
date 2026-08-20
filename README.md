# Búsqueda con Árboles en una Cuadrícula 10x20

Proyecto en Python que resuelve el problema de encontrar un camino desde un
punto **Inicio** hasta un punto **Meta** en una cuadrícula de 10 filas x 20
columnas, usando **4 estrategias de búsqueda con árboles**:

1. **Primero en Profundidad (DFS)**
2. **Primero en Anchura (BFS)**
3. **Profundidad Iterativa (IDDFS)**
4. **Bidireccional**

Todo está hecho con lógica simple, sin librerías de búsqueda ya hechas:
armamos el árbol nosotros mismos, nodo por nodo.

---

## ¿Cómo correrlo?

```bash
python3 main.py
```

Esto va a:
- Imprimir la cuadrícula en la consola.
- Correr las 4 búsquedas.
- Mostrar en consola cuántos nodos generó cada una, cuántas soluciones
  encontró, el mejor camino, y sus complejidades.
- Guardar los árboles completos en archivos `.txt` (uno por estrategia).
- Guardar un resumen completo en `resultados.txt`.

---

## Estructura del proyecto (un archivo = una responsabilidad)

| Archivo                | Qué hace |
|-------------------------|----------|
| `nodo.py`               | Clase `Nodo`: una celda del árbol (posición, padre, hijos, profundidad). |
| `estructuras_datos.py`  | Clases `Cola` (FIFO) y `Pila` (LIFO), hechas a mano. |
| `cuadricula.py`         | Clase `Cuadricula`: el mapa 10x20, obstáculos y vecinos válidos. |
| `arbol.py`              | Clase `Arbol`: guarda el árbol completo y lo dibuja/exporta. |
| `dfs.py`                | Búsqueda Primero en Profundidad. |
| `bfs.py`                | Búsqueda Primero en Anchura. |
| `iddfs.py`              | Búsqueda por Profundidad Iterativa. |
| `bidireccional.py`      | Búsqueda Bidireccional. |
| `main.py`                | Arma todo, corre las 4 búsquedas y guarda resultados. |

---

## Idea general (para entenderlo fácil)

Imagina la cuadrícula como un tablero de 10x20 casillas. Desde cada casilla
te puedes mover a la casilla de **arriba, abajo, izquierda o derecha**
(si no es un obstáculo ni se sale del tablero).

El **árbol de búsqueda** se arma así:
- La **raíz** es la casilla de Inicio.
- Cada vez que nos movemos a una casilla vecina no visitada, esa casilla
  se convierte en un **hijo** del nodo actual.
- Así, el árbol va creciendo de verdad en memoria: cada `Nodo` conoce a
  su padre y a sus hijos. Por eso decimos que el árbol es **explícito**
  (lo podemos dibujar e imprimir completo, no es solo una idea abstracta).

### ¿Qué es un "nodo estéril"?

Es un nodo que **ya visitamos** y por lo tanto ya no nos sirve volver a
expandir (no genera caminos nuevos). Los guardamos en una **Cola** para
no repetirlos y no entrar en bucles infinitos.

---

## Las 4 estrategias, explicadas simple

### 1. Primero en Profundidad (DFS)
Usa una **Pila**. Baja por un camino hasta el fondo (hasta que ya no
puede seguir o llega a la meta) antes de probar otro camino.
- Encuentra *un* camino, pero no necesariamente el más corto.
- Gasta poca memoria (solo guarda el camino actual).

### 2. Primero en Anchura (BFS)
Usa una **Cola**. Revisa primero todos los vecinos del nivel 1, luego
todos los del nivel 2, y así sucesivamente.
- La primera vez que llega a la meta, ese camino es el **más corto posible**.
- Gasta más memoria porque puede llegar a guardar un nivel entero del árbol.

### 3. Profundidad Iterativa (IDDFS)
Es DFS pero con un límite de profundidad que va subiendo de a poco
(0, 1, 2, 3, ...), repitiendo la búsqueda desde cero cada vez.
- Encuentra el camino más corto (como BFS)...
- ...pero gastando poca memoria (como DFS).
- El costo es que repite trabajo varias veces (por eso genera más nodos
  en total, aunque cada intento gasta poca memoria).

### 4. Bidireccional
Lanza **dos búsquedas en anchura al mismo tiempo**: una desde el Inicio
hacia adelante, y otra desde la Meta hacia atrás. Cuando los dos árboles
"se tocan" en el medio, unimos los dos caminos.
- Suele ser la más rápida, porque cada lado solo necesita recorrer más
  o menos la mitad de la distancia total.

---

## Complejidades (con b = ramificación máxima = 4, d = profundidad de
la solución, m = profundidad máxima del árbol)

| Estrategia      | Tiempo        | Espacio        |
|------------------|---------------|----------------|
| DFS               | O(b^m)        | O(b·m)         |
| BFS               | O(b^d)        | O(b^d)         |
| IDDFS             | O(b^d)        | O(b·d)         |
| Bidireccional     | O(b^(d/2))    | O(b^(d/2))     |

Estas mismas complejidades quedan impresas en pantalla y guardadas en
`resultados.txt` al correr el programa, junto con datos reales medidos
(nodos generados, nodos visitados y pasos) para poder comparar la teoría
contra lo que realmente pasó en la cuadrícula 10x20.

---

## Archivos que se generan al correr `main.py`

- `arbol_dfs.txt` — árbol completo de DFS.
- `arbol_bfs.txt` — árbol completo de BFS.
- `arbol_iddfs.txt` — árbol completo del último intento de IDDFS (el que encontró la solución).
- `arbol_bidireccional_desde_inicio.txt` y `arbol_bidireccional_desde_meta.txt` — los dos árboles de la búsqueda bidireccional.
- `resultados.txt` — resumen con todas las soluciones encontradas, el mejor camino de cada estrategia, y las complejidades.

---

## Personalizar

En `main.py`, dentro de la función `crear_cuadricula_de_ejemplo()`, se
pueden cambiar los obstáculos. También se pueden cambiar el `inicio` y
la `meta` (son tuplas `(fila, columna)`, con fila de 0 a 9 y columna de
0 a 19).
