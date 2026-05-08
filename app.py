from flask import Flask, request, jsonify
from flask_cors import CORS
from busquedas import ejecutar_dfs, ejecutar_bfs, ejecutar_ucs
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
CORS(app)


CONEXIONES = {
    "JILOYORK": {"CDMX": 125, "QRO": 513},
    "MORELOS": {"QRO": 524},
    "CDMX": {"JILOYORK": 125, "QRO": 423, "HGO": 491},
    "HGO": {"CDMX": 491, "QRO": 356, "MEXICALI": 109, "MONTERREY": 346},
    "QRO": {
        "SLP": 203,
        "MORELOS": 514,
        "JILOYORK": 513,
        "CDMX": 423,
        "MONTERREY": 603,
        "SONORA": 437,
        "HGO": 356,
        "MEXICALI": 313,
        "AGUASCALIENTES": 599
    },
    "SLP": {"AGUASCALIENTES": 309, "QRO": 203},
    "AGUASCALIENTES": {"SLP": 390, "QRO": 203},
    "SONORA": {"QRO": 437, "MEXICALI": 394},
    "MEXICALI": {"MONTERREY": 296, "HGO": 309, "QRO": 313},
    "MONTERREY": {"MEXICALI": 296, "QRO": 603, "HGO": 346}
}
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/api/busquedas/todas", methods=["POST"])
def ejecutar_todas():
    data = request.get_json() or {}

    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion_puzzle = data.get("solucion_puzzle", [1, 2, 3, 4])

    ciudad_inicial = data.get("ciudad_inicial", "JILOYORK").upper()
    ciudad_destino = data.get("ciudad_destino", "MONTERREY").upper()

    resultado_dfs = ejecutar_dfs(estado_inicial, solucion_puzzle)
    resultado_bfs = ejecutar_bfs(estado_inicial, solucion_puzzle)
    resultado_ucs = ejecutar_ucs(CONEXIONES, ciudad_inicial, ciudad_destino)

    return jsonify({
        "busqueda_profundidad_DFS": resultado_dfs,
        "busqueda_amplitud_BFS": resultado_bfs,
        "busqueda_costo_uniforme_UCS": resultado_ucs
    })


@app.route("/api/busquedas/dfs", methods=["POST"])
def dfs():
    data = request.get_json() or {}
    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion = data.get("solucion", [1, 2, 3, 4])

    return jsonify(ejecutar_dfs(estado_inicial, solucion))


@app.route("/api/busquedas/bfs", methods=["POST"])
def bfs():
    data = request.get_json() or {}
    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion = data.get("solucion", [1, 2, 3, 4])

    return jsonify(ejecutar_bfs(estado_inicial, solucion))


@app.route("/api/busquedas/ucs", methods=["POST"])
def ucs():
    data = request.get_json() or {}
    ciudad_inicial = data.get("ciudad_inicial", "JILOYORK").upper()
    ciudad_destino = data.get("ciudad_destino", "MONTERREY").upper()

    return jsonify(ejecutar_ucs(CONEXIONES, ciudad_inicial, ciudad_destino))


if __name__ == "__main__":
    app.run(debug=True, port=8000)