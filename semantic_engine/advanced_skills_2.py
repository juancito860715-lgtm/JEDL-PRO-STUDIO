import random
from collections import Counter

# --- SK22: Resonancia de Letras Histórica ---
def sk22_letter_resonance(historico_ayer, num_a_significados, dias_pasados=30):
    """
    Analiza las letras de los últimos N días para encontrar patrones.
    En lugar de mirar solo ayer, mira qué letras han sido más frecuentes en la narrativa reciente.
    """
    frecuencias_letras = Counter()
    
    # Analizamos los últimos N días (simulando un contexto)
    # (En un entorno real, aquí recibiríamos el historial de N días)
    # Para simplificar, usamos los significados de ayer y los multiplicamos por el peso histórico
    for num in historico_ayer:
        for sig in num_a_significados.get(num, []):
            for letra in sig.replace(" ", ""):
                frecuencias_letras[letra] += 1
                
    # Evaluamos los 100 números de hoy
    puntajes = []
    for num_cand in range(100):
        num_str = str(num_cand).zfill(2)
        significados_cand = num_a_significados.get(num_str, [])
        
        mejor_puntaje = 0
        for sig in significados_cand:
            # Puntuamos según la frecuencia de sus letras
            score = sum(frecuencias_letras[letra] for letra in sig.replace(" ", ""))
            if score > mejor_puntaje:
                mejor_puntaje = score
                
        puntajes.append((num_str, mejor_puntaje))
        
    puntajes.sort(key=lambda x: x[1], reverse=True)
    return [p[0] for p in puntajes[:15]]


# --- SK23: Híbrido de Anagramas y Semántica ---
def sk23_anagram_semantic(historico_ayer, num_a_significados, grafo, sinonimos):
    """
    Genera palabras con las letras de ayer, pero las puntúa por su conexión semántica.
    """
    letras_ayer = Counter()
    significados_ayer_set = set()
    
    for num in historico_ayer:
        for sig in num_a_significados.get(num, []):
            significados_ayer_set.add(sig)
            letras_ayer.update(sig.replace(" ", ""))
            
    def puede_formarse(palabra):
        temp = letras_ayer.copy()
        for letra in palabra.replace(" ", ""):
            if temp[letra] > 0:
                temp[letra] -= 1
            else:
                return False
        return True

    puntajes = []
    for num_cand in range(100):
        num_str = str(num_cand).zfill(2)
        significados_cand = num_a_significados.get(num_str, [])
        
        score_total = 0
        for sig_hoy in significados_cand:
            if puede_formarse(sig_hoy):
                # Puntuación semántica
                if sig_hoy in significados_ayer_set:
                    score_total += 10
                elif any(sig_hoy in grafo.get(sig_ayer, []) for sig_ayer in significados_ayer_set):
                    score_total += 5
                elif any(sig_hoy in sinonimos.get(sig_ayer, []) for sig_ayer in significados_ayer_set):
                    score_total += 3
                else:
                    score_total += 1 # Solo anagrama, sin semántica
                    
        puntajes.append((num_str, score_total))
        
    puntajes.sort(key=lambda x: x[1], reverse=True)
    return [p[0] for p in puntajes[:15]]


# --- SK24: Ventana de Contexto Narrativo ---
def sk24_narrative_window(historico_reciente, num_a_significados, arquetipos, transiciones):
    """
    Usa una ventana de los últimos 7 días para encontrar el arquetipo dominante
    y predecir el futuro.
    """
    conteo_arquetipos = Counter()
    for num in historico_reciente:
        for arq in arquetipos.get(num, []):
            conteo_arquetipos[arq] += 1
            
    if not conteo_arquetipos:
        return []
        
    dominante = conteo_arquetipos.most_common(1)[0][0]
    resoluciones = transiciones.get(dominante, [])
    
    candidatos = []
    for num_str, arqs in arquetipos.items():
        if any(r in arqs for r in resoluciones):
            candidatos.append(num_str)
            
    random.shuffle(candidatos)
    return candidatos[:15]


# --- SK25: Densidad de Letras Histórica (Desempate) ---
def sk25_historical_density(historico_completo, num_a_significados):
    """
    Mide qué tan frecuente es cada número en el histórico (como desempate).
    """
    conteo_numeros = Counter(historico_completo)
    
    # Ordenamos por frecuencia, pero solo para desempatar
    ranking = [num for num, _ in conteo_numeros.most_common()]
    
    # Rellenamos con los que faltan hasta 15
    for i in range(100):
        num_str = str(i).zfill(2)
        if num_str not in ranking:
            ranking.append(num_str)
            
    return ranking[:15]