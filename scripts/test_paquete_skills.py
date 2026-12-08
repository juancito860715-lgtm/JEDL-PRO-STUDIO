import json
import sys
from collections import Counter
import random

# Importamos las skills
try:
    from semantic_engine import advanced_skills_2 as skills
except ImportError:
    import advanced_skills_2 as skills

# --- DICCIONARIOS DE ARQUETIPOS (Para SK24) ---
ARQUETIPOS = {
    "peligro": ["04", "08", "21", "28", "32", "40", "41", "42", "43", "44", "45", "47", "50", "51", "53", "61", "63", "64", "67", "69", "70", "71", "72", "77", "81", "82", "83", "84", "86", "95", "96", "99"],
    "amor": ["02", "12", "13", "14", "15", "16", "17", "20", "24", "33", "35", "36", "37", "39", "49", "53", "54", "56", "57", "58", "59", "60", "62", "66", "73", "75", "76", "79", "80", "88", "90", "93", "98"],
    "muerte": ["03", "07", "09", "33", "47", "53", "54", "64", "67", "68", "78", "83", "91", "92", "98"],
    "riqueza": ["10", "25", "28", "34", "36", "38", "40", "45", "50", "51", "53", "56", "67", "72", "76", "77", "78", "83", "84", "87", "89", "93", "94"],
    "viaje": ["00", "01", "03", "10", "12", "23", "26", "31", "37", "38", "45", "46", "52", "55", "72", "73", "79", "82", "84", "91", "92"],
    "salud": ["26", "40", "46", "51", "61", "67", "74", "78", "80"],
    "traicion": ["12", "21", "32", "33", "34", "35", "37", "39", "41", "43", "50", "58", "63", "65", "66", "69", "74", "95", "96"],
    "hogar": ["04", "15", "16", "18", "19", "20", "22", "23", "24", "25", "27", "29", "31", "34", "35", "36", "48", "54", "57", "62", "65", "67", "70", "71", "73", "77", "78", "82", "84", "85", "87", "88", "90", "92", "96"],
    "naturaleza": ["01", "02", "05", "06", "07", "09", "10", "11", "13", "14", "16", "17", "18", "19", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "37", "38", "39", "41", "42", "43", "44", "45", "46", "48", "54", "55", "56", "59", "60", "62", "65", "68", "69", "70", "71", "72", "73", "74", "75", "76", "80", "83", "85", "87", "88", "89", "91", "92", "94", "97", "99"],
    "sagrado": ["00", "05", "18", "27", "32", "33", "40", "57", "60", "62", "68", "78", "83", "86", "89", "98"]
}

TRANSICIONES = {
    "peligro": ["salud", "muerte", "riqueza", "traicion"],
    "amor": ["traicion", "hogar", "peligro", "salud"],
    "muerte": ["sagrado", "naturaleza", "amor", "riqueza"],
    "riqueza": ["peligro", "viaje", "amor", "traicion"],
    "viaje": ["riqueza", "hogar", "peligro", "amor"],
    "salud": ["amor", "naturaleza", "riqueza", "sagrado"],
    "traicion": ["peligro", "muerte", "riqueza", "amor"],
    "hogar": ["amor", "viaje", "peligro", "riqueza"],
    "naturaleza": ["hogar", "amor", "riqueza", "sagrado"],
    "sagrado": ["riqueza", "peligro", "muerte", "amor"]
}

# Invertir arquetipos para que sea Número -> Lista de Arquetipos
NUM_A_ARQUETIPOS = {}
for arq, nums in ARQUETIPOS.items():
    for n in nums:
        NUM_A_ARQUETIPOS.setdefault(n, []).append(arq)

def cargar_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"No se pudo cargar {path}: {e}")
        return None

def main():
    print("🚀 Iniciando Test del Paquete de Skills (V2 - Con Consenso)...")
    
    historico = cargar_json("data/historico.json")
    source = cargar_json("data/semantic-dictionary/source.json")
    curation = cargar_json("data/semantic-dictionary/curation.json")
    
    if not all([historico, source, curation]):
        print("❌ Faltan archivos base.")
        sys.exit(1)
        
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

    DIAS_CONTEXTO = 7
    resultados = {"SK22": 0, "SK23": 0, "SK24": 0, "SK26_Consenso": 0}
    dias_evaluados = 0
    
    for i in range(DIAS_CONTEXTO, len(historico) - 1):
        # Simulamos 3 parejas
        ayer_numeros = [historico[i-1], historico[i-2], historico[i-3]] 
        historial_reciente = [historico[j] for j in range(i-DIAS_CONTEXTO, i)]
        num_hoy = historico[i]
        
        # Calcular Top 15 para cada skill
        top_22 = skills.sk22_letter_resonance(ayer_numeros, num_a_significados)
        top_23 = skills.sk23_anagram_semantic(ayer_numeros, num_a_significados, grafo, sinonimos)
        top_24 = skills.sk24_narrative_window(historial_reciente, num_a_significados, NUM_A_ARQUETIPOS, TRANSICIONES)
        
        # --- SK26: EL CONSENSO (Votación) ---
        votos = Counter()
        for n in top_22: votos[n] += 1
        for n in top_23: votos[n] += 1
        for n in top_24: votos[n] += 1
        
        # Ordenar por votos. Si hay empate, que el azar decida (para no sesgar)
        candidatos = list(votos.keys())
        random.shuffle(candidatos)
        candidatos.sort(key=lambda x: votos[x], reverse=True)
        top_26 = candidatos[:15]
        
        # Relleno si el consenso no llega a 15
        while len(top_26) < 15:
            azar = str(random.randint(0, 99)).zfill(2)
            if azar not in top_26:
                top_26.append(azar)
        
        # Verificar aciertos
        if num_hoy in top_22: resultados["SK22"] += 1
        if num_hoy in top_23: resultados["SK23"] += 1
        if num_hoy in top_24: resultados["SK24"] += 1
        if num_hoy in top_26: resultados["SK26_Consenso"] += 1
        
        dias_evaluados += 1
        
    print("\n" + "="*40)
    print("📊 RESULTADOS DEL PAQUETE DE SKILLS (V2)")
    print("="*40)
    print(f"Días evaluados: {dias_evaluados}")
    for skill, aciertos in resultados.items():
        porcentaje = (aciertos / dias_evaluados) * 100
        print(f"{skill}: {aciertos} aciertos | Hit Rate: {porcentaje:.2f}%")
    print(f"Baseline del azar: 15.00%")
    print("="*40)

if __name__ == "__main__":
    main()
