# GanttFlow — Vitrine de visual personalizado Power BI

Case público estático e independente do visual privado. Apresenta uma prévia ilustrativa de cronograma, seis módulos interativos, contrato de 22 papéis de dados em quatro grupos, controles de qualidade e limites do roadmap.

Baseline auditado: 3ef27dd (29/09/2026 BRT), versão 0.1.0.3. 27 registros no CSV de demonstração privado, seis grupos de formatação declarados, cinco indicadores temporais derivados. Sete workflows consecutivos aprovados; run 36649852361 confirmou typecheck, lint, empacotamento, auditoria de dependências de produção e artefato .pbiviz. A vitrine não distribui o pacote, não executa o visual original, não afirma homologação no Desktop nem certificação AppSource.

[Site](https://peruzini.github.io/bi-analytics-portfolio/ganttflow/)

[Captura desktop](preview.png) · [Captura mobile](mobile.png)


## EXP-04B — Validação da vitrine

Chromium 1440/768/390/320 px: seis módulos e quatro grupos de campos em cada resolução, totalizando 40 combinações interativas; 22 papéis de dados distintos, sete linhas do cronograma ilustrativo, sem overflow da página, erros JavaScript ou requisições externas. Capturas da vitrine HTML, não do visual nativo.

## EXP-04C — Laboratório interativo de cronograma

Utiliza 27 registros sintéticos do CSV de demonstração auditado (3ef27dd), com subconjunto de campos de identificação, datas, progresso e responsável. 22 atividades-folha, cinco marcos, desvio final de +10 dias corridos. Hierarquia navegável, busca, filtro de status com ancestrais, escala mensal/semanal, baseline alternável, seleção e detalhes. O laboratório HTML é uma implementação independente; recursos adicionais não representam funcionalidades homologadas no visual Power BI original.

Regressão Chromium 1440/768/390/320 px: hierarquia, filtros, datas, desvios, escala, baseline, seleção e reset aprovados. Ajustado overflow de um rótulo em 320 px e retestado 4/4. Sem requisições externas ou erros JS durante os testes. [Desktop](lab-preview.png) · [Mobile](lab-mobile.png).
