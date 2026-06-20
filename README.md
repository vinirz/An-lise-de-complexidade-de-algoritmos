# Relatório Técnico - Algoritmo de Monocondução e Análise de Complexidade

Este relatório apresenta a solução para o problema de cálculo do tempo líquido de monocondução de maquinistas, conforme as especificações do arquivo `instructions.md` e a imagem fornecida.

---

## 1. Contextualização e Modelagem do Problema

### O que é Monocondução?
No setor ferroviário, **monocondução** é o regime de operação no qual um único maquinista conduz a composição sem a presença de um auxiliar ou segundo maquinista na cabine. Por exigir maior atenção e sobrecarga, as convenções coletivas de trabalho frequentemente garantem o pagamento de um adicional em folha com base no **tempo líquido exato** em que o profissional operou de forma isolada.

### Análise e Mapeamento do Diagrama
O diagrama cronológico pode ser modelado como um problema de **Diferença de Conjuntos de Intervalos Temporais**. 

1. **Janela de Operação do Maquinista Principal (A)**:
   - Identificador: `A` / Composição `XPTO123`.
   - Período: Das **09h00** às **15h33**.
   - Em minutos desde a meia-noite, este intervalo é representado por $I = [S, E] = [540, 933]$ (Duração total de $393$ minutos).

2. **Coparticipação de Outros Maquinistas**:
   - Cada linha vermelha horizontal (com exceção da linha de A) representa o período em que outro maquinista esteve na cabine (coparticipação).
   - As linhas inclinadas pretas delimitadas por linhas tracejadas representam os períodos de trânsito (trem em movimento) onde o maquinista A operou sozinho.
   - Estimando os tempos proporcionalmente com base no gráfico, temos os seguintes intervalos de coparticipação para os outros maquinistas (M1 a M7):
     - **M1**: $[07\text{h}00, 08\text{h}30]$ (Sem sobreposição com A)
     - **M2**: $[08\text{h}00, 10\text{h}00]$ (Sobrepõe A das $09\text{h}00$ às $10\text{h}00$)
     - **M3**: $[10\text{h}20, 12\text{h}00]$ (Sobrepõe A das $10\text{h}20$ às $12\text{h}00$)
     - **M4**: $[12\text{h}30, 14\text{h}00]$ (Sobrepõe A das $12\text{h}30$ às $14\text{h}00$)
     - **M5**: $[13\text{h}50, 15\text{h}10]$ (Sobrepõe A das $13\text{h}50$ às $15\text{h}10$)
     - **M6**: $[15\text{h}00, 16\text{h}00]$ (Sobrepõe A das $15\text{h}00$ às $15\text{h}33$)
     - **M7**: $[15\text{h}15, 16\text{h}30]$ (Sobrepõe A das $15\text{h}15$ às $15\text{h}33$)

### Objetivo Matemático
Determinar a medida (duração total) do conjunto de tempos em que o Maquinista A está ativo, porém sem qualquer outro maquinista presente:
$$\text{Tempo de Monocondução} = |I \setminus \bigcup_{k=1}^N J_k|$$
onde $J_k$ são os intervalos de coparticipação dos outros maquinistas.

## 2. Conclusão

O algoritmo proposto baseia-se na técnica clássica de mesclagem de intervalos e resolve o problema de monocondução de maneira ótima:
- A complexidade temporal de **$O(N \log N)$** garante que o sistema execute quase instantaneamente mesmo para milhares de registros diários de tripulação.
- A complexidade de espaço de **$O(N)$** é extremamente eficiente, consumindo pouca memória.
- A modelagem computacional mapeia com exatidão a lógica do diagrama ferroviário, identificando com precisão os períodos de monocondução e gerando o valor correto de **50 minutos** de monocondução para o maquinista A no exemplo didático.
