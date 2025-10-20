# Análise da Solução de Programação Dinâmica para Controle de Estoque

## TL;DR
**Esta solução proporciona uma base robusta para tomada de decisão em gestão de estoques, especialmente útil em ambientes com consumo variável e necessidade de minimizar custos totais.**

## Sumário:<a id="sumario"></a>
-   [**Formulação do Problema**](#formulacao-do-problema)
-   [**Abordagens Implementadas**](#abordagens-implementadas)
-   [**Tratamento de Incerteza**](#tratamento-de-incerteza)
-   [**Componentes de Custo**](#componentes-de-custo)
-   [**Verificação de Consistência**](#verificacao-de-consistencia)
-   [**Vantagens da Abordagem**](#vantagens-da-abordagem)
-   [**Colaboradores**](#colaboradores)

## <a id="formulacao-do-problema">[**Formulação do Problema**](#sumario)</a>


### **Estados**
- `dia`: Representa o dia atual
- `estoque_atual`: Representa a quantidade em estoque
- O espaço de estados é limitado por `max_estoque_possivel` para viabilidade computacional

### **Decisões**
- `pedido`: Quantidade a ser pedida a cada dia (`min_total_pedidos` [0] a `max_total_pedidos` [20])
- A decisão ótima minimiza o custo total considerando incerteza no consumo

### **Função de Transição**
```python
estoque_pos_consumo = estoque_atual + pedido - consumo_real
```
- O estoque futuro depende do estoque atual, pedido realizado e consumo real

### **Função Objetivo**
Minimizar o custo total composto por:
- `custo_pedido(pedido)`: Custo fixo + variável por pedido
- `custo_estoque(estoque)`: Custo de armazenagem
- `custo_falta(falta)`: Custo por estoque insuficiente

## <a id="abordagens-implementadas">[**Abordagens Implementadas**](#sumario)</a>

### **1. Versão Recursiva com Memorização**

**Estrutura:**
```python
def analise_recursiva(dia, estoque_atual):
    # Caso base: final do período
    if dia >= dias: return 0, []
    
    # Memorização
    if (dia, estoque_atual) in memo_recursiva: 
        return memo_recursiva[(dia, estoque_atual)]
    
    # Explora decisões possíveis
    for pedido in range(min_total_pedidos, max_total_pedidos + 1):
        # Avalia diferentes cenários de consumo
        for consumo_real in [consumo_est-1, consumo_est, consumo_est+1]:
            # Calcula custo e transição de estado
            custo_hoje, estoque_futuro = custo_dia(pedido, estoque_atual, consumo_real)
            custo_futuro, decisoes = analise_recursiva(dia + 1, estoque_futuro)
```

**Características:**
- **Top-down**: Começa do estado inicial e explora recursivamente
- **Memorização**: Armazena resultados calculados em `memo_recursiva`
- **Otimização**: Evita recálculos de subproblemas idênticos

### **2. Versão Iterativa (Bottom-Up)**

**Estrutura:**
```python
def analise_iterativa(estoque_inicial_val):
    # Inicializa tabela
    tabela = [[float('inf')] * tamanho_estoque for _ in range(dias + 1)]
    decisoes = [[0] * tamanho_estoque for _ in range(dias + 1)]
    
    # Preenche do final para o início
    for dia in range(dias - 1, -1, -1):
        for idx_estoque in range(tamanho_estoque):
            # Encontra decisão ótima para cada estado
            for pedido in range(0, max_total_pedidos + 1):
                # Avalia cenários de consumo
```

**Características:**
- **Bottom-up**: Resolve subproblemas menores primeiro
- **Tabela DP**: Armazena custos ótimos e decisões para todos os estados
- **Eficiência**: Evita overhead de chamadas recursivas

## <a id="tratamento-de-incerteza">[**Tratamento de Incerteza**](#sumario)</a>

### **Abordagem Minimax**
```python
for consumo_real in [max(1, consumo_est - 1), consumo_est, consumo_est + 1]:
```
- Considera 3 cenários de consumo: pessimista, esperado e otimista
- Escolhe decisões que performam bem no pior caso

## <a id="componentes-de-custo">[**Componentes de Custo**](#sumario)</a>

### **Funções de Custo Específicas:**
- **Custo de Pedido**: `10 + 2 * quantidade` (custo fixo + variável)
- **Custo de Estoque**: `0.5 * estoque` (armazenagem por unidade)
- **Custo de Falta**: `15 * falta` (penalidade por estoque negativo)

## <a id="verificacao-de-consistencia">[**Verificação de Consistência**](#sumario)</a>


### **Validação Cruzada:**
```python
def verificar_consistencia(custo_rec, custo_it, decisoes_rec, decisoes_it):
```
- Compara resultados das duas implementações
- Garante que ambas produzem soluções equivalentes
- Valida a corretude da implementação

## <a id="vantagens-da-abordagem">[**Vantagens da Abordagem**](#sumario)</a>

1. **Otimização Global**: Encontra política ótima para todo o período
2. **Tratamento de Incerteza**: Considera variações no consumo
3. **Eficiência Computacional**: Memorização evita explosão combinatória
4. **Flexibilidade**: Fácil adaptação para diferentes parâmetros e custos

## <a id="colaboradores">[**Colaboradores**](#sumario)</a>

### **Stephany Borzi Marques** - **RM 557351**
### **Denise Senise** - **RM 556006**
### **Mateus Leme** - **RM 557803**
### **David Gabriel Gomes Fernandes** - **RM 556020**
### **Vinicius Augusto Neves Prestes** - **RM 559097**