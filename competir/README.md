# COMPETIR — Vitrine Full Stack

Case público estático, separado do protótipo privado. Apresenta três perfis, seis componentes arquiteturais interativos, seis módulos de negócio e evidências documentadas. Não acessa o backend privado, não realiza upload, inscrição ou pagamento real.

Baseline auditado: 6bf3294 (25/11/2026). Contagem na árvore: 24 arquivos page.tsx, 46 arquivos de rotas de API, 11 migrações SQL. Evidências históricas: 70/70 verificações Playwright, 45/45 unitários e 3/3 imagem (run 45632968501); redução p95 SQL 65,5% em benchmark A/B sintético (run 44840906766), não SLA. Fonte interna: docs 37, 50 e 69. Sem produção comercial, pagamentos, biometria ou backup offsite homologados.

[Site](https://peruzini.github.io/bi-analytics-portfolio/competir/)

[Captura desktop](preview.png) · [Captura mobile](mobile.png)


## EXP-03B — Validação da vitrine

Chromium: 1440, 768, 390 e 320 px; três perfis e seis módulos em cada resolução (36 combinações); seis cards de negócio; ausência de overflow, erros JavaScript e requisições externas. Capturas reais da vitrine estática, não da aplicação privada.
