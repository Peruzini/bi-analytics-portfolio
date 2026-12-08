# UX-03A1-R2K1A — Conclusão das verificações nativas restantes

Candidato R2J `3a6165dac1d1aa2b54197cede0a973225de56f62`, cópia isolada. 08/12/2026.

## Resultados
- Sete grupos: movimentos horizontais +4 e restauração observados via UI, dois em R2K1 e cinco em R2K1A. A alteração direta do ValuePattern substituiu o envio de teclas e evitou perda de foco. Os quatro botões laterais permanecem fora do grupo de navegação.
- Quatro filtros individuais: Tipo Caminhão 96,28%; Período 2025-01 98,12%; Área Mina Norte 96,30%; Equipamento Caminhão 01 94,88%. Todos restaurados para 98,00%; a restauração do período exigiu reabrir a lista em chamada separada.
- Salvamento, fechamento normal com confirmação do diálogo e reabertura: PID 39792 → 26284. Geometria x/y/width/height/z das 59 posições e vínculos de 33 filhos em sete grupos preservados; 152 regras em contagem. KPIs globais e indicador Sem filtros ativos após reabertura. Não houve nova comparação integral do conteúdo das regras ou das medidas reserializadas.
- Acessibilidade: 26 valores tabOrder explícitos foram omitidos pelo Desktop após salvamento. Não declarar regressão de navegação por teclado sem testar ordem efetiva; a preservação literal falhou. Cópia local reserializada apresenta 175 arquivos rastreados alterados, não promover ao Git. Origem permanece limpa.
- Mobile nativo: FAIL. Subtítulo truncado na captura e cartão Desvio da meta não posicionado. Inventário estático confirma ausência de mobile.json no cartão de desvio, status de filtros e elementos auxiliares do Hero. Não foi feita revisão integral do canvas nem teste em telefone físico.
- Navegação lateral: Ctrl+clique automatizado em Performance não comprovou mudança de aba; resultado inconclusivo, distinta da sincronização via aba já aprovada. Não inferir defeito sem verificar acionamento real.

## Decisão
Desktop: agrupamentos, filtros e persistência geométrica PASS. Mobile e acessibilidade HOLD. Não alterar candidato original nem main, não replicar o piloto integralmente até tratar essas pendências. Cópia reaberta permanece no Power BI Desktop. Próximo: correção mobile nativa, reconciliação da ordem de tabulação e acionamento da navegação lateral, sem repetir os sete movimentos ou quatro filtros.

[Evidência JSON](../results/v3-ux-03a1-r2k1a-native-checks.json) · [Captura mobile](../results/v3-ux-03a1-r2k1a-mobile.png).
