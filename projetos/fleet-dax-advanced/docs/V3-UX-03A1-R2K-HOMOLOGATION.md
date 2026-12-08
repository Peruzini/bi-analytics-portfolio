# UX-03A1-R2K — Gate de homologação da Visão Executiva Fleet

## Candidato imutável

R2J: `3a6165dac1d1aa2b54197cede0a973225de56f62`, PR #32. O gate não altera PBIP, medidas, visuais, dados ou posições. Revisão da captura nativa R2J: hierarquia, cinco KPIs, filtros, dois gráficos, tabela com oito equipamentos e total, rodapé visíveis. Dois textos auxiliares menores foram preservados após truncamento; separador decimal do KPI Hero diverge da leitura UIA. A captura é histórica, não uma nova execução nativa.

## Evidências já registradas

- R2J: 22 visuais refinados; 59 posições, sete grupos, 33 filhos, 128 medidas, 152 regras e 23 testes registrados.
- R2I-D1: reabertura anterior aprovada; movimento do KPI Hero comprovado e restaurado. Seis movimentos inconclusivos. Os quatro botões de navegação são objetos independentes do grupo lateral; não considerar o conjunto lateral integralmente móvel sem verificar esse comportamento.
- Mobile: 14 arquivos mobile.json existentes no piloto; todos têm visual.json correspondente. Não há evidência de revisão nativa pós-redesign. A revisão anterior não valida o novo piloto.

## Gate automatizado

O workflow executa os contratos UX e funcionais e gera inventário JSON de grupos, posições, medidas, regras, mobile e diferenças frente ao candidato R2J, sem depender de aplicativo Power BI. Verifica que não há alterações no diretório powerbi/fleet, que os vínculos mobile apontam para visuais existentes e que a geometria mobile respeita os limites do layout histórico. Inventário de cobertura dos grupos e KPI, não substitui renderização mobile.

## Gate nativo obrigatório — ainda pendente

1. Abrir cópia isolada do PBIP R2J no Desktop; conferir dados, cinco KPIs e oito linhas da tabela; registrar captura sem filtros.
2. Testar os quatro slicers, sincronização entre páginas e reset; comparar KPIs com valores de referência.
3. Testar seleção/movimento dos sete grupos de forma independente, salvar e reabrir cópia; restaurar posições e confrontar 59 geometrias, sem editar a origem. Verificar especificamente os quatro botões independentes da navegação.
4. Validar ordem de tabulação, rótulos acessíveis, contraste, truncamento, representação de separador decimal e layout mobile nativo. Não confundir arquivos mobile existentes com aceite em dispositivo.
5. Registrar resultado individual PASS/FAIL/INCONCLUSIVO e captura final. Aceite visual do piloto antes de replicar nos demais dashboards.

## Decisão

HOLD para homologação definitiva e replicação: regressão estática nova e testes nativos ainda não executados neste gate. Nenhuma alteração na main, nenhuma publicação ou merge. A automação de Desktop requer sessão interativa controlada; o GitHub CI não prova movimentos reais nem renderização nativa.
