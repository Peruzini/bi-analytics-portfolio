# Radar B3 — Vitrine de engenharia de dados

Case público estático, separado do repositório financeiro privado. Arquitetura com duas fontes, seis módulos interativos, controles transversais e quatro decisões de resiliência. Não consulta fontes de mercado, não executa ordens e não expõe estratégias ou dados financeiros.

Baseline auditado: e046d17 (01/12/2026). Métricas documentadas: universo de 202 ativos, 12.120 registros OHLCV no replay controlado com armazenamento simulado, 53/53 regressões COTAHIST-04C e 20/20 testes históricos do monitor/atualizador. A segunda fonte está integrada em código; homologação recorrente integral não confirmada.

[Site](https://peruzini.github.io/bi-analytics-portfolio/radar/)

[Captura desktop](preview.png)


Validação Chromium: 1440, 768, 390 e 320 px; seis módulos em cada resolução (24 combinações), duas fontes, quatro decisões de resiliência, sem erros JavaScript, overflow ou requisições externas. [Captura mobile](mobile.png).

## EXP-02C — Laboratório de resiliência

Simulação independente no navegador, com 202 registros OHLCV fictícios gerados em memória. Três cenários: normal (202 A), contingência (64 A + 138 B, checkpoint preservado) e bloqueio (201 válidos, 1 inconsistente, publicação bloqueada). O prefixo original é comparado por conteúdo, sem reaproveitar dados reais. A publicação anterior é representada simbolicamente, sem armazenamento operacional. Exportação JSON com 202 registros, estados e eventos; zero chamadas de mercado e zero ordens.

Validação Chromium: 1440, 768, 390, 320 px; 60 combinações etapa/cenário/resolução; 12 exportações e reinicializações; regressão da arquitetura; zero erros JS, overflow de página e requisições externas nos testes.

Capturas: [contingência](demo-fallback.png), [bloqueio](demo-blocked.png), [mobile](demo-mobile.png).

## EXP-02D — Case profissional

[Case completo](CASE.md) e [captura da seção](case-preview.png). Contexto de negócio, solução, decisões de arquitetura, aprendizado, evidências históricas documentadas e limites. Métricas da simulação são explicitamente separadas das evidências do Radar privado.

Regressão Chromium: 1440, 768, 390 e 320 px; case, arquitetura, contingência e bloqueio aprovados sem overflow, erros JavaScript ou requisições externas.

## EXP-02E — Integração ao portfólio

Radar B3 integrado à seção Software Engineering & Automation, ao lado de Cyber Átria. Preservados seis cases analíticos, vinte dashboards e filtros. [Captura da seção](../assets/showcase/software-section.png).

Regressão Chromium: 1440, 768, 390 e 320 px; contagem 6+2, filtros analíticos, imagens, navegação de ambos os cases e simulação Radar aprovadas.
