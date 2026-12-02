# COMPETIR — Vitrine Full Stack

Case público estático, separado do protótipo privado. Apresenta três perfis, seis componentes arquiteturais interativos, seis módulos de negócio e evidências documentadas. Não acessa o backend privado, não realiza upload, inscrição ou pagamento real.

Baseline auditado: 6bf3294 (25/11/2026). Contagem na árvore: 24 arquivos page.tsx, 46 arquivos de rotas de API, 11 migrações SQL. Evidências históricas: 70/70 verificações Playwright, 45/45 unitários e 3/3 imagem (run 45632968501); redução p95 SQL 65,5% em benchmark A/B sintético (run 44840906766), não SLA. Fonte interna: docs 37, 50 e 69. Sem produção comercial, pagamentos, biometria ou backup offsite homologados.

[Site](https://peruzini.github.io/bi-analytics-portfolio/competir/)

[Captura desktop](preview.png) · [Captura mobile](mobile.png)


## EXP-03B — Validação da vitrine

Chromium: 1440, 768, 390 e 320 px; três perfis e seis módulos em cada resolução (36 combinações); seis cards de negócio; ausência de overflow, erros JavaScript e requisições externas. Capturas reais da vitrine estática, não da aplicação privada.

## EXP-03C — Laboratório de produto

Demonstração HTML/JS em memória com três perfis compartilhando estado. Organizador cria e publica evento fictício, define vagas e convida fotógrafo. Fotógrafo pode recusar ou aceitar o convite, preparar três prévias vetoriais fictícias e vincular galeria. Visitante consulta evento publicado, simula uma inscrição e calcula cotação de fotos. Exportação JSON e reinicialização. Sem autenticação real, upload, reserva válida, cobrança, comunicação ou acesso ao backend.

Validação Chromium em 1440, 768, 390 e 320 px: quatro fluxos ponta a ponta aprovados, incluindo bloqueios de ordem, recusa/reenvio, aceite, vínculo, inscrição única, soma de cotação, exportação, reset e ausência de requisições externas. Capturas: [organizador](demo-organizer.png), [fotógrafo](demo-photographer.png), [visitante](demo-visitor.png), [mobile](demo-mobile.png).

## EXP-03D — Case profissional e desempenho

[Case completo](CASE.md), [captura do case](case-preview.png) e [benchmark visual](performance-preview.png). Contexto, solução Full Stack, decisões arquiteturais, evolução por POCs, evidências e limites. Benchmark histórico SQL pareado: 299,194 para 103,260 ms, redução p95 de 65,5%, sem SLA. Métricas HTTP separadas.

Regressão Chromium 1440/768/390/320 px: primeira execução detectou overflow da navegação mobile; corrigido o wrap local, reteste 4/4 PASS para case, proporção do gráfico, arquitetura e três jornadas, sem erros JS ou requisições externas. Nenhuma alteração no protótipo privado.

## EXP-03E — Integração ao portfólio

COMPETIR integrado à categoria Software Engineering & Automation, preservando Cyber Átria, Radar B3 e os seis cases de dados. Contagem geral: nove cases, vinte dashboards, três laboratórios de software. [Captura da seção](../assets/showcase/software-section.png).

Regressão Chromium 1440/768/390/320 px: 6+3 cards, filtros analíticos, imagens, navegação dos três cases e jornada integrada COMPETIR aprovados.
