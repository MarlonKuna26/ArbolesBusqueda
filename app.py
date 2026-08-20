import os
from flask import Flask, render_template, request, jsonify
from cuadricula import Cuadricula
from dfs import busqueda_profundidad
from bfs import busqueda_anchura
from iddfs import busqueda_profundidad_iterativa
from bidireccional import busqueda_bidireccional

app = Flask(__name__)

def crear_cuadricula_de_ejemplo():
    obstaculos = [
        (2, c) for c in range(0, 15)
    ] + [
        (5, c) for c in range(5, 20)
    ] + [
        (8, c) for c in range(0, 12)
    ]
    return Cuadricula(filas=10, columnas=20, obstaculos=obstaculos)

def arbol_a_lista_cronologica(arbol, origen="inicio"):
    """
    Convierte el árbol explícito en una lista de nodos ordenados cronológicamente
    según como fueron insertados. Esto servirá para animar el árbol en JS.
    """
    nodos_json = []
    if not arbol:
        return nodos_json
        
    for nodo in arbol.todos_los_nodos:
        nodos_json.append({
            "id": f"{origen}_{nodo.id}",
            "posicion": f"{nodo.posicion}",
            "padre": f"{origen}_{nodo.padre.id}" if nodo.padre else None,
            "profundidad": nodo.profundidad,
            "origen": origen
        })
    return nodos_json

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/buscar", methods=["POST"])
def buscar():
    data = request.json
    metodo = data.get("metodo", "dfs")
    
    meta_fila = int(data.get("meta_fila", 9))
    meta_columna = int(data.get("meta_columna", 19))
    inicio_fila = int(data.get("inicio_fila", 0))
    inicio_columna = int(data.get("inicio_columna", 0))
    
    cuadricula = crear_cuadricula_de_ejemplo()
    inicio = (inicio_fila, inicio_columna)
    meta = (meta_fila, meta_columna)
    
    if metodo == "dfs":
        res = busqueda_profundidad(cuadricula, inicio, meta)
    elif metodo == "bfs":
        res = busqueda_anchura(cuadricula, inicio, meta)
    elif metodo == "iddfs":
        res = busqueda_profundidad_iterativa(cuadricula, inicio, meta)
    elif metodo == "bidireccional":
        res = busqueda_bidireccional(cuadricula, inicio, meta)
    else:
        return jsonify({"error": "Método desconocido"}), 400
        
    arbol_nodos = arbol_a_lista_cronologica(res.get("arbol"), "inicio")
    arbol_secundario_nodos = arbol_a_lista_cronologica(res.get("arbol_secundario"), "meta")
    
    return jsonify({
        "nombre": res["nombre"],
        "nodos_generados": res["nodos_generados"],
        "nodos_visitados": res["nodos_visitados"],
        "pasos": res["pasos"],
        "pasos_hasta_objetivo": res.get("pasos_hasta_objetivo", 0),
        "complejidad_tiempo": res["complejidad_tiempo"],
        "complejidad_espacio": res["complejidad_espacio"],
        "mejor_solucion": res["mejor_solucion"],
        "soluciones": res.get("soluciones", []),
        "arbol_nodos": arbol_nodos,
        "arbol_secundario_nodos": arbol_secundario_nodos,
        "inicio_pos": f"{inicio}",
        "meta_pos": f"{meta}"
    })

if __name__ == "__main__":
    app.run(debug=True)
