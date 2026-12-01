# CYBER ÁTRIA — Automação de processos e qualidade de dados

**Case profissional | Projeto próprio | MVP | Python e engenharia de software**

[Explorar a vitrine interativa](https://peruzini.github.io/bi-analytics-portfolio/cyberatria/)

## Problema de negócio

Estruturar a análise técnica inicial de sites autorizados como um processo repetível e rastreável. O desafio é transformar observações dispersas em registros padronizados e informações adequadas à revisão humana, sem interpretar automaticamente um indício como vulnerabilidade confirmada.

## Solução desenvolvida

Robô modular em Python 3.11+, com entrada estruturada, validação de elegibilidade, orquestração de lotes, processamento, persistência SQLite, exportações CSV/JSON e fila de revisão. O projeto separa testes offline da execução operacional e mantém controle humano sobre decisões comerciais.

## Decisões de engenharia

| Decisão | Benefício pretendido | Evidência ou limite |
| --- | --- | --- |
| Separação de responsabilidades | Manutenibilidade e testabilidade | Módulos e testes existentes |
| Persistência e estados | Rastreabilidade e recuperação offline | SQLite e fila local implementados |
| Importação idempotente | Evitar duplicação de registros | Validações offline |
| CI independente da operação | Testar sem nova coleta | 264 testes aprovados em 13/10/2026 |
| Revisão humana | Preservar controle sobre decisões | Nenhum contato liberado automaticamente |

## Resultados comprovados

- Piloto inicial documentado: 6/6 análises concluídas, 0 erros de execução, 6 registros vinculados aos leads.
- CI offline da main em 13/10/2026: 264 testes executados, resultado OK (run 38439044731).
- Execução operacional MVP-12-D: workflow concluído com sucesso (run 38449840075), incluindo relatórios e consolidação SQLite.
- Baseline auditado: commit e8520eb, 13/10/2026, do repositório privado.

São resultados históricos, não métricas de disponibilidade, escala em produção, ganho financeiro ou certificação de segurança. Os logs originais pertencem ao repositório privado; os identificadores são referências de rastreabilidade interna.

## Aprendizado

A classificação técnica isolada não foi suficiente para priorização comercial no piloto inicial. A evolução do produto incorporou informações estruturadas para revisão humana. Não se afirma ganho de receita, redução de tempo ou eficácia comercial sem mensuração.

## Competências técnicas

Python, modularização, SQLite, CSV/JSON, contratos de dados, tratamento de estado, PowerShell, Git, GitHub Actions, testes automatizados, qualidade e governança de dados.

## Demonstração pública

A vitrine inclui um diagrama interativo e um simulador estático de cinco etapas com seis registros exclusivamente fictícios. Não executa coleta, não acessa o robô real, não persiste dados em banco de produção e não disponibiliza o código proprietário.

- [Arquitetura](https://peruzini.github.io/bi-analytics-portfolio/cyberatria/#arquitetura)
- [Demonstração](https://peruzini.github.io/bi-analytics-portfolio/cyberatria/#demonstracao)
- [Captura desktop](demo-preview.png)

## Limites

Fila local implementada e testada offline. Agendamento contínuo e integração automática com CRM não confirmados. MVP-12-E estava em draft na auditoria e não integra o baseline. Nenhum alvo, cliente, dado interno ou credencial é publicado.

