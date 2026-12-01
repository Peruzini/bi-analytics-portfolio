# Indicadores de Projetos — Project Intelligence

Vitrine HTML interativa de PMO e BI, sobre os CSVs tratados existentes. Dados sintéticos e fotografia fixa de 31/12/2025.

## Galeria

### 01 — Carteira de demandas
[![Carteira](gallery/carteira.png)](gallery/carteira.png)

### 02 — Prazos e backlog
[![Prazos](gallery/prazos.png)](gallery/prazos.png)

### 03 — Entregas e ciclo
[![Entregas](gallery/entregas.png)](gallery/entregas.png)

## Executar

Na raiz do repositório, execute python -m http.server 8081 --bind 127.0.0.1 e abra http://127.0.0.1:8081/labs/projetos/.

Filtros de mês, equipe, prioridade, tipo e status, seleção por gráficos e exportação CSV. Carteira e Prazos filtram pela criação; Entregas filtra pela conclusão e restringe às concluídas. Status é desabilitado nessa página. A data de referência permanece fixa.

## Evidências e limites

180 demandas, 102 concluídas, 78 abertas, 42 em andamento, 68 abertas vencidas, 87,18% do backlog vencido, 64 entregas no prazo, taxa de 62,75% e ciclo médio de 17,85 dias. Totais conciliados com o estudo original. Capturas reais do Chromium em 1440 px; conferência básica das três páginas em 1440 e 390 px, filtros, limpeza e ausência de erros JS. Não houve nova homologação Power BI, teste exaustivo de acessibilidade ou implantação pública. Exportação CSV implementada, não testada nesta rodada. Não existe série histórica de backlog ou medição de produtividade individual.

[Documentação técnica](../../projetos/indicadores-projetos/README.md).
