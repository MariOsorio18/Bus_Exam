from arbol import Nodo
import heapq


def reconstruir_camino(nodo):
    camino = []
    while nodo is not None:
        camino.append(nodo.get_datos())
        nodo = nodo.get_padre()
    camino.reverse()
    return camino


def generar_hijos_puzzle(nodo):
    dato = nodo.get_datos()

    hijo_izq = Nodo([dato[1], dato[0], dato[2], dato[3]])
    hijo_cen = Nodo([dato[0], dato[2], dato[1], dato[3]])
    hijo_der = Nodo([dato[0], dato[1], dato[3], dato[2]])

    nodo.set_hijos([hijo_izq, hijo_cen, hijo_der])
    return nodo.get_hijos()


# ---------------- DFS ----------------
def buscar_solucion_DFS_rec(nodo_inicial, solucion, visitados):
    visitados.append(nodo_inicial.get_datos())

    if nodo_inicial.get_datos() == solucion:
        return nodo_inicial

    for nodo_hijo in generar_hijos_puzzle(nodo_inicial):
        if nodo_hijo.get_datos() not in visitados:
            sol = buscar_solucion_DFS_rec(nodo_hijo, solucion, visitados)
            if sol is not None:
                return sol

    return None


def ejecutar_dfs(estado_inicial, solucion):
    visitados = []
    nodo_inicial = Nodo(estado_inicial)
    nodo_solucion = buscar_solucion_DFS_rec(nodo_inicial, solucion, visitados)

    if nodo_solucion:
        camino = reconstruir_camino(nodo_solucion)
        return {
            "encontrado": True,
            "camino": camino,
            "pasos": len(camino) - 1,
            "visitados": len(visitados)
        }

    return {
        "encontrado": False,
        "camino": [],
        "pasos": 0,
        "visitados": len(visitados)
    }


# ---------------- BFS ----------------
def ejecutar_bfs(estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = []

    nodo_inicial = Nodo(estado_inicial)
    nodos_frontera.append(nodo_inicial)

    while len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            camino = reconstruir_camino(nodo)
            return {
                "encontrado": True,
                "camino": camino,
                "pasos": len(camino) - 1,
                "visitados": len(nodos_visitados)
            }

        for hijo in generar_hijos_puzzle(nodo):
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                nodos_frontera.append(hijo)

    return {
        "encontrado": False,
        "camino": [],
        "pasos": 0,
        "visitados": len(nodos_visitados)
    }


# ---------------- UCS ----------------
def ejecutar_ucs(conexiones, estado_inicial, solucion):
    contador = 0
    nodos_visitados = []
    frontera = []

    nodo_inicial = Nodo(estado_inicial)
    nodo_inicial.set_costo(0)

    heapq.heappush(frontera, (0, contador, nodo_inicial))

    while frontera:
        costo_actual, _, nodo = heapq.heappop(frontera)

        if nodo.en_lista(nodos_visitados):
            continue

        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            camino = reconstruir_camino(nodo)
            return {
                "encontrado": True,
                "camino": camino,
                "costo_total": nodo.get_costo(),
                "pasos": len(camino) - 1,
                "visitados": len(nodos_visitados)
            }

        ciudad_actual = nodo.get_datos()

        if ciudad_actual in conexiones:
            hijos = []

            for ciudad_hija, costo in conexiones[ciudad_actual].items():
                hijo = Nodo(ciudad_hija)
                hijo.padre = nodo
                hijo.set_costo(nodo.get_costo() + costo)
                hijos.append(hijo)

                if not hijo.en_lista(nodos_visitados):
                    contador += 1
                    heapq.heappush(frontera, (hijo.get_costo(), contador, hijo))

            nodo.set_hijos(hijos)

    return {
        "encontrado": False,
        "camino": [],
        "costo_total": 0,
        "pasos": 0,
        "visitados": len(nodos_visitados)
    }