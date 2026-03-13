# Formigueiro com rotas alternativas e becos
formigueiro_complexo = {
    'Entrada': ['Tunel_Norte', 'Tunel_Sul'],
    
    # Rota Norte (Caminho mais longo)
    'Tunel_Norte': ['Entrada', 'Câmara_Vazia', 'Câmara_Rainha'],
    'Câmara_Vazia': ['Tunel_Norte', 'Beco_Sem_Saida'],
    'Beco_Sem_Saida': ['Câmara_Vazia'],
    
    # Rota Sul (Caminho mais curto para a comida)
    'Tunel_Sul': ['Entrada', 'Estoque_Alimento'],
    
    # O Destino
    'Estoque_Alimento': ['Tunel_Sul', 'Câmara_Rainha'],
    'Câmara_Rainha': ['Estoque_Alimento', 'Tunel_Norte']
}


def encontrar_caminho_detalhado(grafo, inicio, destino):
    fila = [[inicio]]
    visitados = set()
    analises = 0 # Contador de esforço

    while fila:
        caminho = fila.pop(0)
        no_atual = caminho[-1]
        analises += 1 # O computador está "pensando" aqui

        if no_atual == destino:
            return caminho, analises

        if no_atual not in visitados:
            for vizinho in grafo.get(no_atual, []):
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                fila.append(novo_caminho)
            
            visitados.add(no_atual)

    return None, analises

# Executando o teste
rota, esforco = encontrar_caminho_detalhado(formigueiro_complexo, 'Entrada', 'Estoque_Alimento')

if rota is None:
    print("Sem caminhos possíveis")
    print(f"Analises: {esforco}")
else:
    print(f"--- Relatório da Formiga ---")
    print(f"Melhor Rota encontrada: {' -> '.join(rota)}")
    print(f"Número de câmaras analisadas: {esforco}")
