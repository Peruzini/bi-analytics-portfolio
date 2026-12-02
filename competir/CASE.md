# COMPETIR — Events & Photography Platform

**Case profissional | Projeto próprio | Full Stack e gestão de produto**

[Explorar a vitrine](https://peruzini.github.io/bi-analytics-portfolio/competir/)

## Problema e solução

A proposta reúne organizadores, fotógrafos e participantes em uma plataforma de eventos, inscrições, cobertura fotográfica e catálogo. O protótipo privado integra jornadas de negócio, regras de autorização, dados relacionais e processamento assíncrono de imagens.

A aplicação utiliza Next.js 15, React 19 e TypeScript, PostgreSQL 16, armazenamento de objetos RustFS/S3 e worker Node.js/Sharp. Docker Compose sustenta o ambiente local; GitHub Actions e Playwright apoiam a validação.

## Decisões de arquitetura

| Decisão | Objetivo e evidência |
| --- | --- |
| Modelagem relacional | Entidades, relacionamentos, 11 migrações SQL versionadas |
| Separação de responsabilidades | 24 arquivos de páginas e 46 arquivos de rotas de API no baseline; não são serviços independentes |
| Armazenamento de objetos e worker | Originais segregados, prévias e miniaturas processadas de forma assíncrona |
| Paginação por cursor | Testes de integridade com 1.001 e 5.000 atividades sintéticas |
| Otimização SQL | Eliminar contagem redundante sem filtros efetivos, preservando resultados |
| Qualidade e continuidade | CI, testes de integração, recuperação isolada e verificação de integridade |

## Gestão de produto

O desenvolvimento evoluiu por POCs e incrementos homologados: base de fotógrafo, upload/processamento, catálogo, interface integrada, organizadores, inscrições fictícias, convites, notificações e gestão operacional. Requisitos, critérios de aceite, PRs e documentação foram utilizados para separar implementação, homologação e liberação.

A operação comercial, pagamentos reais, biometria, backup offsite e hospedagem comercial permanecem fora do escopo aprovado. A comissão prevista no projeto não constitui receita validada. Nenhuma implantação é inferida de merges ou testes.

## Otimização mensurada

Benchmark A/B SQL sintético pareado de 21/11/2026, run interna 44840906766, 17 amostras após três aquecimentos, mesmo runner e mesmas linhas/páginas.

| Métrica | Antes | Depois |
| --- | ---: | ---: |
| Latência p95 da transação | 299,194 ms | 103,260 ms |

Redução relativa: (299,194 - 103,260) / 299,194 = **65,5%**, arredondada. A latência anterior foi aproximadamente 2,90 vezes a posterior. A otimização evitou uma contagem redundante sem filtros efetivos, mantendo os resultados e critérios de acesso.

As rodadas separadas de paginação HTTP em build compilado, com 1.001 e 5.000 atividades sintéticas, registraram p95 entre 17,231 e 21,294 ms (aproximadamente 17–22 ms). Referências internas: runs 44842753805 e 44843818336, doc 50. São métricas distintas do benchmark SQL. A distribuição sintética não representa tráfego comercial, rede externa, concorrência ou SLA.

## Qualidade e evidências históricas

Baseline auditado: 6bf3294, 25/11/2026, repositório privado.

- 70/70 verificações Playwright; 45/45 testes unitários; 3/3 testes de imagens; typecheck e build aprovados (run 45632968501, doc 69).
- Paginação e integridade de até 5.000 atividades fictícias (doc 50).
- Recuperação isolada de banco e objetos aprovada em CI (run 44910928547, doc 55); não certifica backup offsite.
- Smoke local documentado por saída fornecida pelo responsável em 25/11/2026; não é confirmação atual dos serviços.
- Aceite manual de acessibilidade informado pelo responsável, sem logs independentes.

Os identificadores são referências de rastreabilidade interna; código, logs e dados originais permanecem privados.

## Demonstração pública

O laboratório HTML/JavaScript permite alternar os três perfis com estado compartilhado: criar e publicar um evento fictício, convidar/aceitar cobertura, vincular prévias vetoriais, simular inscrição e calcular cotação. Não há autenticação, upload, reserva ou cobrança real. Quatro fluxos ponta a ponta foram aprovados em Chromium (1440, 768, 390 e 320 px).

[Arquitetura](https://peruzini.github.io/bi-analytics-portfolio/competir/#arquitetura) · [Laboratório](https://peruzini.github.io/bi-analytics-portfolio/competir/#demonstracao) · [Desempenho](https://peruzini.github.io/bi-analytics-portfolio/competir/#desempenho)

## Competências

Full Stack, TypeScript, React, Next.js, PostgreSQL, SQL, S3, Node.js, processamento assíncrono, Docker, CI/CD, testes, arquitetura, gestão de produto e desempenho.

## Limites

Protótipo privado/local, não produto comercial em produção. Nenhuma alegação de receita, SLA, escalabilidade comercial ou redução de custos não medida. A vitrine não acessa o COMPETIR operacional.

