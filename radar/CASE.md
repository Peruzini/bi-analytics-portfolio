# Radar B3 — Financial Data Engineering Platform

**Case profissional | Projeto próprio | Engenharia de dados e automação**

[Explorar vitrine interativa](https://peruzini.github.io/bi-analytics-portfolio/radar/)

## Problema de negócio

Atualizar séries temporais de um universo de ativos sem depender exclusivamente da disponibilidade de uma única fonte. Limites de requisição, interrupções e diferenças de formato tornam necessário preservar o progresso, validar a compatibilidade e impedir que dados incompletos substituam uma publicação válida.

## Solução desenvolvida

Pipeline de pesquisa financeira com integração REST e arquivo diário, normalização OHLCV, processamento incremental, controle de estado e proveniência. A camada de orquestração em Google Apps Script e GitHub Actions coordena os componentes; Python e JavaScript apoiam aquisição, validação e pesquisa. O armazenamento e a camada de consumo utilizam Google Drive e Sheets.

A arquitetura pública é resumida. Não é um serviço de investimento, não fornece sinais de negociação e não executa ordens.

## Decisões de arquitetura

| Decisão | Objetivo | Evidência ou limite |
| --- | --- | --- |
| Contratos explícitos por fonte | Não confundir formato, origem e convenção dos dados | Normalização e testes de integração documentados |
| Checkpoint e retomada | Preservar registros já capturados | Replay controlado com cursor preservado |
| Contingência controlada | Evitar dependência exclusiva de uma fonte | Segunda fonte integrada em código; aceite recorrente integral não confirmado na auditoria |
| Gate de qualidade | Bloquear incompatibilidade ou cobertura insuficiente | Validações e regressões documentadas |
| Proveniência | Permitir auditoria e recuperação | Manifestos, hashes e registros de origem |
| Separação de pesquisa e operação | Manter decisões humanas e evitar ordens automáticas | Projeto de pesquisa; sem execução de ordens |

## Evidências técnicas documentadas

Baseline de auditoria: commit e046d17 de 01/12/2026, repositório privado.

| Indicador | Contexto |
| --- | --- |
| 202 ativos | Universo reconciliado na recuperação documentada em 01/12/2026 |
| 12.120 registros OHLCV | Replay controlado do adaptador com armazenamento simulado; comparação por campo |
| 53/53 testes | Regressões documentadas da integração COTAHIST-04C: 11 dirigidos Node, 17 regressões M3 e 25 regressões Python |
| 20/20 testes | Validação histórica offline do monitor de staging e atualizador, 26/10/2026 |

Referências internas de rastreabilidade: SW-COTAHIST-01-RECOVERY, SW-COTAHIST-04C-ROUTING e SW-P03-VISUAL-REFRESH-CONTROLADO. Os documentos e dados originais permanecem privados. Estes números são evidências de desenvolvimento documentadas, não resultados de uma nova execução, certificação de dados financeiros ou de disponibilidade em produção.

## Laboratório público de resiliência

A demonstração em JavaScript gera 202 registros OHLCV fictícios, sem consultas externas e sem acesso ao Radar operacional.

| Cenário | Fonte A | Fonte B | Válidos | Decisão simulada |
| --- | ---: | ---: | ---: | --- |
| Normal | 202 | 0 | 202 | Publicação |
| Contingência | 64 | 138 | 202 | Publicação; prefixo preservado |
| Inconsistência | 64 | 138 | 201 | Bloqueio; versão anterior representada simbolicamente |

Homologação da vitrine EXP-02C: 60 combinações etapa/cenário/resolução, 12 exportações JSON e 12 reinicializações aprovadas em Chromium. Zero requisições externas durante os testes e zero ordens. A divisão 64/138 é ilustrativa, não corresponde a uma execução financeira real.

[Arquitetura](https://peruzini.github.io/bi-analytics-portfolio/radar/#arquitetura) · [Simulação](https://peruzini.github.io/bi-analytics-portfolio/radar/#demonstracao) · [Captura contingência](demo-fallback.png) · [Captura bloqueio](demo-blocked.png)

## Aprendizado

Disponibilidade de uma fonte não comprova equivalência de dados. A qualidade depende de identidade, sessão, convenção, cobertura e evidências de integridade. A decisão de publicação precisa permanecer separada do simples sucesso da ingestão.

## Competências demonstradas

Python, JavaScript, Node.js, Google Apps Script, APIs REST, ingestão incremental, séries temporais, contratos de dados, reconciliação, checkpoints, Google Drive/Sheets, Git, GitHub Actions, testes automatizados e governança.

## Limites

Nenhum dado real de mercado, posição financeira, regra proprietária, credencial ou código operacional é disponibilizado. Não se afirma rentabilidade, redução de custo ou tempo não medida, SLA ou homologação integral da segunda fonte. Esta vitrine não altera o Radar privado.

