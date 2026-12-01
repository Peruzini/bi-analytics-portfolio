# EquipAnalytics — Data Quality Center

Vitrine HTML interativa de engenharia de dados e BI, com três páginas, dados sintéticos e identidade visual do portfólio.

## Galeria

### 01 — Pipeline & escala
[![Pipeline e escala](gallery/pipeline.png)](gallery/pipeline.png)

### 02 — Qualidade de dados
[![Qualidade de dados](gallery/qualidade.png)](gallery/qualidade.png)

### 03 — Eficiência operacional
[![Eficiência operacional](gallery/operacao.png)](gallery/operacao.png)

## Executar
Na raiz do repositório: \`python -m http.server 8081 --bind 127.0.0.1\`. Abra \`http://127.0.0.1:8081/labs/equipanalytics/\`. Navegação, troca de escopo, filtros por unidade e categoria e exportação CSV sem CDN ou npm.

## Evidências e limites
- Pipeline e qualidade: [registro histórico CI 100k](../../projetos/big-data-equipamentos/results/ci-100k.json), Spark 3.5.7 local[2], 14/09/2026; 7 testes aprovados, 100.200 registros Bronze, 99.698 Silver, 302 rejeições e 200 versões duplicadas.
- Eficiência operacional: [agregados da amostra](../../projetos/big-data-equipamentos/examples/monthly_kpis.csv) e [oráculo manual](../../projetos/big-data-equipamentos/examples/expected.json); 4 eventos válidos de 10 registros recebidos. Não são agregados do processamento de 100 mil eventos.
- Consumo ponderado = litros totais / horas totais. Alertas não diagnosticam fraude ou falha mecânica.
- Capturas reais do Chromium. Verificação em 1440, 390 e 320 px: três páginas, quatro KPIs em cada, largura sem overflow, troca de escopo, filtros, reset e exportação CSV. Sem erros JavaScript observados.
- Não houve nova execução do Spark, benchmark distribuído ou transposição Power BI. Não é implantação pública do site.

[Projeto técnico](../../projetos/big-data-equipamentos/README.md).
