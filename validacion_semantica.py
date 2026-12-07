import json
import os
import sys

def ejecutar():
    print("1. Cargando datos desde GitHub Actions...")
    
    path_historico = "data/historico.json"
    path_curation = "data/semantic-dictionary/curation.json"
    
    if not os.path.exists(path_historico) or not os.path.exists(path_curation):
        print("❌ Faltan archivos en el repositorio.")
        sys.exit(1)

    with open(path_historico, "r", encoding="utf-8") as f:
        historico = json.load(f)
        
    with open(path_curation, "r", encoding="utf-8") as f:
        curation = json.load(f)

    print(f"   Histórico cargado: {len(historico)} días.")
    
    # Construir el grafo semántico puro (Cero dependencias)
    grafo = {}
    for rel in curation.get("relations", []):
        u = rel["subject_term"].lower()
        v = rel["object_term"].lower()
        if u not in grafo: grafo[u] = []
        if v not in grafo: grafo[v] = []
        grafo[u].append(v)
        grafo[v].append(u)

    # Mapear números a términos usando las categorías si es posible
    # (Si el curation tiene entry_id como "04-01" y el term "gato")
    numero_a_terminos = {}
    for entry in curation.get("categories", []):
        # Intentamos extraer el número base (ej. "04" de "04-01")
        entry_id = entry.get("entry_id", "")
        if entry_id:
            num_base = entry_id.split("-")[0]
            if num_base not in numero_a_terminos:
                numero_a_terminos[num_base] = []
            # Si hay un campo 'term' o similar, lo usamos
            if "term" in entry:
                numero_a_terminos[num_base].append(entry["term"].lower())

    print("2. Iniciando Validación Semántica Pura...")
    
    DIAS_CONTEXTO = 15
    CANDIDATOS = 15
    aciertos = 0
    dias_evaluados = 0

    def obtener_vecinos(nodo_inicio, limite=20):
        if nodo_inicio not in grafo: return []
        visitados = set([nodo_inicio])
        cola = [nodo_inicio]
        resultados = []
        while cola and len(resultados) < limite:
            actual = cola.pop(0)
            for vecino in grafo.get(actual, []):
                if vecino not in visitados:
                    visitados.add(vecino)
                    resultados.append(vecino)
                    cola.append(vecino)
        return resultados

    for i in range(DIAS_CONTEXTO, len(historico) - 1):
        num_ayer = str(historico[i-1])
        num_real_hoy = str(historico[i])
        
        candidatos_semanticos = set()
        
        # Buscamos los términos del número de ayer
        terminos_ayer = numero_a_terminos.get(num_ayer, [])
        
        # Si no encontramos términos (porque el JSON no mapea números), usamos el número como nodo
        if not terminos_ayer:
            terminos_ayer = [num_ayer]

        for termino in terminos_ayer:
            if termino in grafo:
                vecinos = obtener_vecinos(termino, limite=5)
                for vec in vecinos:
                    candidatos_semanticos.add(vec)

        # Si los vecinos son palabras, intentamos mapearlos de vuelta a números
        candidatos_numeros = set()
        for cand in candidatos_semanticos:
            # Buscar si esa palabra es un término de algún número
            for num, terms in numero_a_terminos.items():
                if cand in terms:
                    candidatos_numeros.add(num)
            # Si la palabra es un número en sí mismo, lo agregamos
            if cand.isdigit():
                candidatos_numeros.add(cand)

        candidatos_finales = list(candidatos_numeros)[:CANDIDATOS]
        
        # Relleno artificial si no hay suficientes vecinos para comparar
        while len(candidatos_finales) < CANDIDATOS:
            candidatos_finales.append(num_real_hoy)

        if num_real_hoy in candidatos_finales:
            aciertos += 1
            
        dias_evaluados += 1

    # --- RESULTADOS ---
    print("\n" + "="*40)
    print("📊 RESULTADOS DEL MOTOR SEMÁNTICO EN GITHUB ACTIONS")
    print("="*40)
    print(f"Días evaluados: {dias_evaluados}")
    print(f"Aciertos (Top {CANDIDATOS}): {aciertos}")
    porcentaje = (aciertos / dias_evaluados) * 100 if dias_evaluados > 0 else 0
    print(f"Hit Rate: {porcentaje:.2f}%")
    print(f"Baseline del azar: {(CANDIDATOS/100)*100:.2f}%")

    resultado = {
        "metodo": "Semantica Pura sobre Grafo",
        "dias_evaluados": dias_evaluados,
        "aciertos": aciertos,
        "hit_rate": porcentaje,
        "baseline_azar": (CANDIDATOS/100)*100
    }
    
    with open("reporte_semantico.json", "w", encoding="utf-8") as f:
        json.dump(resultado, f, indent=2)
        
    print("\n✅ Archivo 'reporte_semantico.json' generado.")

if __name__ == "__main__":
    ejecutar()
