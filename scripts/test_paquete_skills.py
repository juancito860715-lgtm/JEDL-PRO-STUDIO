import json
import sys
# IMPORTANTE: Importamos desde la carpeta semantic_engine
from semantic_engine import advanced_skills_2 as skills

def cargar_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"No se pudo cargar {path}: {e}")
        return None

def main():
    print("🚀 Iniciando Test del Paquete de Skills...")
    
    historico = cargar_json("data/historico.json")
    source = cargar_json("data/semantic-dictionary/source.json")
    curation = cargar_json("data/semantic-dictionary/curation.json")
    
    if not all([historico, source, curation]):
        print("❌ Faltan archivos base.")
        sys.exit(1)
        
    # Preparar diccionarios
    num_a_significados = {}
    entries = source if isinstance(source, list) else source.get("entries", [])
    for entry in entries:
        num = str(entry.get("number", "")).zfill(2)
        term = entry.get("term", "").lower()
        if num and term:
            num_a_significados.setdefault(num, []).append(term)
            
    grafo = {}
    for rel in curation.get("relations", []):
        u, v = rel["subject_term"].lower(), rel["object_term"].lower()
        grafo.setdefault(u, []).append(v)
        grafo.setdefault(v, []).append(u)
        
    sinonimos = {}
    for group in curation.get("synonym_groups", []):
        canonical = group["canonical"].lower()
        for var in group["variants"]:
            sinonimos.setdefault(canonical, []).append(var.lower())
            sinonimos.setdefault(var.lower(), []).append(canonical)

    # (Arquetipos simplificados para SK24)
    arquetipos = {} 
    transiciones = {} 
    
    # --- EVALUACIÓN ---
    DIAS_CONTEXTO = 7
    resultados = {"SK22": 0, "SK23": 0, "SK24": 0, "SK25": 0}
    dias_evaluados = 0
    
    for i in range(DIAS_CONTEXTO, len(historico) - 1):
        # Simulamos 3 parejas con los últimos 3 días
        ayer_numeros = [historico[i-1], historico[i-2], historico[i-3]] 
        num_hoy = historico[i]
        
        # Calcular Top 15 para cada skill
        top_22 = skills.sk22_letter_resonance(ayer_numeros, num_a_significados)
        top_23 = skills.sk23_anagram_semantic(ayer_numeros, num_a_significados, grafo, sinonimos)
        # top_24 = skills.sk24_narrative_window(ayer_numeros, num_a_significados, arquetipos, transiciones)
        top_25 = skills.sk25_historical_density(historico[:i], num_a_significados)
        
        # Verificar aciertos
        if num_hoy in top_22: resultados["SK22"] += 1
        if num_hoy in top_23: resultados["SK23"] += 1
        # if num_hoy in top_24: resultados["SK24"] += 1
        if num_hoy in top_25: resultados["SK25"] += 1
        
        dias_evaluados += 1
        
    print("\n" + "="*40)
    print("📊 RESULTADOS DEL PAQUETE DE SKILLS")
    print("="*40)
    print(f"Días evaluados: {dias_evaluados}")
    for skill, aciertos in resultados.items():
        porcentaje = (aciertos / dias_evaluados) * 100
        print(f"{skill}: {aciertos} aciertos | Hit Rate: {porcentaje:.2f}%")
    print(f"Baseline del azar: 15.00%")
    print("="*40)

if __name__ == "__main__":
    main()