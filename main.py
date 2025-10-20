import random
# random.seed(42)  # para reprodutibilidade de resultados

dias = 7
estoque_inicial = 10
max_total_pedidos = 20
min_total_pedidos = 0
max_estoque_possivel = estoque_inicial + dias * max_total_pedidos

valor_pedido = 10
valor_estoque = 0.5
valor_falta = 15
memo_recursiva = {}
padrao_semanal = [random.randint(5, 20) for _ in range(7)]

def custo_pedido(quantidade):
    return valor_pedido + 2 * quantidade

def custo_estoque(estoque):
    return valor_estoque * estoque

def custo_falta(falta):
    return valor_falta * falta

def calc_custo_total(custo_hoje, custo_futuro):
    return custo_hoje + custo_futuro

def consumo_estimado_dia(dia):
    return padrao_semanal[dia % 7]

def custo_dia(pedido, estoque_atual, consumo_real):
    """Calcula custo do dia considerando estoque positivo e negativo"""
    estoque_pos_consumo = estoque_atual + pedido - consumo_real
    
    custo_total = custo_pedido(pedido)
    
    if estoque_pos_consumo >= 0:
        custo_total += custo_estoque(estoque_pos_consumo)
    else:
        custo_total += custo_falta(-estoque_pos_consumo)
    
    return custo_total, estoque_pos_consumo

def analise_recursiva(dia, estoque_atual):
    if dia >= dias:
        return 0, []
    
    if (dia, estoque_atual) in memo_recursiva:
        return memo_recursiva[(dia, estoque_atual)]
    
    consumo_est = consumo_estimado_dia(dia)
    melhor_custo = float('inf')
    melhor_decisao = None
    
    for pedido in range(min_total_pedidos, max_total_pedidos + 1):
        pior_custo_consumo = float('inf')
        melhores_decisoes_para_pedido = []
        
        for consumo_real in [max(1, consumo_est - 1), consumo_est, consumo_est + 1]:
            custo_hoje, estoque_pos_consumo = custo_dia(pedido, estoque_atual, consumo_real)
            estoque_futuro = max(-max_estoque_possivel, min(estoque_pos_consumo, max_estoque_possivel))
            
            custo_futuro, decisoes_futuras = analise_recursiva(dia + 1, estoque_futuro)
            custo_total = calc_custo_total(custo_hoje, custo_futuro)
            
            if custo_total < pior_custo_consumo:
                pior_custo_consumo = custo_total
                melhores_decisoes_para_pedido = [pedido] + decisoes_futuras
        
        if pior_custo_consumo < melhor_custo:
            melhor_custo = pior_custo_consumo
            melhor_decisao = melhores_decisoes_para_pedido
    
    memo_recursiva[(dia, estoque_atual)] = (melhor_custo, melhor_decisao)
    return melhor_custo, melhor_decisao

def analise_iterativa(estoque_inicial_val):
    tamanho_estoque = 2 * max_estoque_possivel + 1
    offset = max_estoque_possivel
    
    tabela = [[float('inf')] * tamanho_estoque for _ in range(dias + 1)]
    decisoes = [[0] * tamanho_estoque for _ in range(dias + 1)]
    
    for e in range(tamanho_estoque):
        tabela[dias][e] = 0
    
    for dia in range(dias - 1, -1, -1):
        consumo_est = consumo_estimado_dia(dia)
        
        for idx_estoque in range(tamanho_estoque):
            estoque_atual = idx_estoque - offset
            
            melhor_custo = float('inf')
            melhor_pedido = 0
            
            for pedido in range(min_total_pedidos, max_total_pedidos + 1):
                custo_total_pedido = float('inf')
                
                for consumo_real in [max(1, consumo_est - 1), consumo_est, consumo_est + 1]:
                    custo_hoje, estoque_pos_consumo = custo_dia(pedido, estoque_atual, consumo_real)
                    
                    idx_estoque_futuro = estoque_pos_consumo + offset
                    idx_estoque_futuro = max(0, min(idx_estoque_futuro, tamanho_estoque - 1))
                    
                    custo_futuro = tabela[dia + 1][idx_estoque_futuro]
                    custo_total = calc_custo_total(custo_hoje, custo_futuro)
                    
                    custo_total_pedido = min(custo_total_pedido, custo_total)
                
                if custo_total_pedido < melhor_custo:
                    melhor_custo = custo_total_pedido
                    melhor_pedido = pedido
            
            tabela[dia][idx_estoque] = melhor_custo
            decisoes[dia][idx_estoque] = melhor_pedido
    
    idx_inicial = estoque_inicial_val + offset
    return tabela[0][idx_inicial], decisoes

def calcular_custos():
    custo_rec, decisoes_rec = analise_recursiva(0, estoque_inicial)
    custo_it, decisoes_it = analise_iterativa(estoque_inicial)
    
    return custo_rec, custo_it, decisoes_rec, decisoes_it

def decisao_iterativa(decisoes_it, estoque_inicial):
    offset = max_estoque_possivel
    estoque_atual = estoque_inicial
    decisoes_iterativa_caminho = []
    
    for dia in range(min(7, dias)):
        idx_estoque = estoque_atual + offset
        pedido = decisoes_it[dia][idx_estoque]
        decisoes_iterativa_caminho.append(pedido)
        
        consumo_est = consumo_estimado_dia(dia)
        consumo_real = consumo_est
        estoque_atual = max(-max_estoque_possivel, min(estoque_atual + pedido - consumo_real, max_estoque_possivel))
    
    print(f"Decisões Iterativa (primeiros {min(7, len(decisoes_iterativa_caminho))} dias): {decisoes_iterativa_caminho}")

def verificar_consistencia(custo_rec, custo_it, decisoes_rec, decisoes_it):
    print(f"Custo Recursivo: {custo_rec:.2f}")
    print(f"Custo Iterativo: {custo_it:.2f}")
    print(f"Decisões Recursiva (primeiros {min(7, len(decisoes_rec))} dias): {decisoes_rec[:7]}")
    decisao_iterativa(decisoes_it, estoque_inicial)

    if abs(custo_rec - custo_it) < 0.01:
        print("✓ Resultados consistentes entre ambas as implementações")
        return True
    else:
        print("✗ Diferença significativa nos resultados")
        return False

def execucao_principal():
    print(f"Padrão semanal de consumo: {padrao_semanal}")
    print(f"Estoque inicial: {estoque_inicial}")
    custo_rec, custo_it, decisoes_rec, decisoes_it = calcular_custos()
    return verificar_consistencia(custo_rec, custo_it, decisoes_rec, decisoes_it)

if __name__ == "__main__":
    execucao_principal()