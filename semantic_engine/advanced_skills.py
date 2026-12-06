# --- SKILLS EN PYTHON PURO (SIN DEPENDENCIAS) ---

# SK17: prospective_reconstruction
from collections import deque

def bfs_shortest_path(grafo, inicio, fin):
    if inicio not in grafo or fin not in grafo:
        return None
    if inicio == fin:
        return [inicio]
    previo = {inicio: None}
    cola = deque([inicio])
    while cola:
        actual = cola.popleft()
        for vecino in grafo.get(actual, []):
            if vecino in previo:
                continue
            previo[vecino] = actual
            if vecino == fin:
                camino = []
                nodo = fin
                while nodo is not None:
                    camino.append(nodo)
                    nodo = previo[nodo]
                return camino[::-1]
            cola.append(vecino)
    return None

def sk17_prospective_reconstruction(grafo, nodo_pasado, nodo_presente):
    camino = bfs_shortest_path(grafo, nodo_pasado, nodo_presente)
    if camino is None:
        return {"camino": [], "candidatos": []}
    ultimo = camino[-1]
    candidatos = list(grafo.get(ultimo, []))
    return {"camino": camino, "candidatos": candidatos}

# SK18: paradigmatic_expansion
def sk18_paradigmatic_expansion(grafo, nodo, diccionario_sinonimos):
    resultado = []
    vistos = set()
    for item in list(diccionario_sinonimos.get(nodo, [])) + list(grafo.get(nodo, [])):
        if item not in vistos:
            vistos.add(item)
            resultado.append(item)
    return resultado

# SK19: syntagmatic_bridge
from collections import deque

def sk19_syntagmatic_bridge(grafo, nodo_a, nodo_b):
    if nodo_a not in grafo or nodo_b not in grafo:
        return None
    if nodo_a == nodo_b:
        return [nodo_a]
    previo = {nodo_a: None}
    cola = deque([nodo_a])
    while cola:
        actual = cola.popleft()
        for vecino in grafo.get(actual, []):
            if vecino in previo:
                continue
            previo[vecino] = actual
            if vecino == nodo_b:
                camino = []
                nodo = nodo_b
                while nodo is not None:
                    camino.append(nodo)
                    nodo = previo[nodo]
                return camino[::-1]
            cola.append(vecino)
    return None

# SK20: narrative_coherence_checker
from collections import deque

def existe_camino(grafo, inicio, fin):
    if inicio not in grafo or fin not in grafo:
        return False
    if inicio == fin:
        return True
    visitados = {inicio}
    cola = deque([inicio])
    while cola:
        actual = cola.popleft()
        for vecino in grafo.get(actual, []):
            if vecino == fin:
                return True
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(vecino)
    return False

def sk20_narrative_coherence_checker(grafo, secuencia_nodos):
    for i in range(len(secuencia_nodos) - 1):
        if not existe_camino(grafo, secuencia_nodos[i], secuencia_nodos[i + 1]):
            return False
    return True

# SK21: semantic_density
def sk21_semantic_density(grafo):
    grados = {}
    for origen, destinos in grafo.items():
        grados[origen] = grados.get(origen, 0) + len(destinos)
        for destino in destinos:
            grados[destino] = grados.get(destino, 0) + 1
    ordenados = sorted(grados.items(), key=lambda par: par[1], reverse=True)
    return ordenados[:10]

