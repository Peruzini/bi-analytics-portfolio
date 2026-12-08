# GanttFlow — Project Controls for Power BI

**Visual personalizado próprio · Candidato 0.1.0.27 · 07/12/2026**

[Experimentar laboratório HTML](https://peruzini.github.io/bi-analytics-portfolio/ganttflow/#demonstracao) · [Vitrine do produto](https://peruzini.github.io/bi-analytics-portfolio/ganttflow/)

![Laboratório HTML independente](lab-preview.png)

## Problema e solução
Transformar dados de atividades em cronogramas executivos no Power BI: EAP hierárquica, progresso, marcos, baseline/forecast/actual, desvios, dependências e interação com filtros. Produto dirigido a PMOs, engenharia e planejamento.

## Evidência nativa representativa
Versão 0.1.0.27: 22 papéis de dados preservados em dois visuais; teste de completude segmentada, com 5/5 testes unitários do carregador e typecheck/lint/build aprovados na etapa. Seis temas, três idiomas, tooltip premium, legenda configurável, zoom, busca, filtros e hierarquia interativa validados em ciclos anteriores representativos.

| Registros de origem | Recebidos | Atividades | Estado |
|---:|---:|---:|---|
| 2.999 | 2.999 | 2.848 | Íntegro |
| 3.000 | 3.000 | 2.849 | Alerta preventivo |
| 3.001 | 3.001 | 2.850 | Íntegro |
| 5.000 | 5.000 | 4.749 | Íntegro |

A contagem de atividades não inclui todos os registros de resumo. O aviso em 3.000 protege contra falsa confirmação de completude. O teste não constitui benchmark de desempenho sustentado nem garantia de capacidade universal.

## Laboratório público
27 registros sintéticos, 22 atividades-folha, cinco marcos e desvio final +10 dias. Busca, filtros, ancestrais, zoom semanal/mensal, baseline e detalhes. Implementação HTML independente, não o visual nativo. Capturas públicas são da demonstração HTML. Nenhum código comercial, PBIVIZ ou PBIX privado distribuído.

## Maturidade
Candidato funcional com validação representativa no Desktop; comercialização em preparação. Power BI Service, desempenho sustentado, ciclo de vida, revisão de dependências, licenciamento e AppSource permanecem pendentes. Não anunciado como certificado Microsoft ou publicado na loja.

**Stack:** TypeScript, Power BI Visual SDK, DOM/HTML/Less, testes, versionamento Git e empacotamento PBIVIZ.

## Histórico do laboratório HTML

### EXP-04B — Validação da vitrine

Chromium 1440/768/390/320 px: seis módulos e quatro grupos de campos em cada resolução, totalizando 40 combinações interativas; 22 papéis de dados distintos, sete linhas do cronograma ilustrativo, sem overflow da página, erros JavaScript ou requisições externas. Capturas da vitrine HTML, não do visual nativo.

## EXP-04C — Laboratório interativo de cronograma

Utiliza 27 registros sintéticos do CSV de demonstração auditado (3ef27dd), com subconjunto de campos de identificação, datas, progresso e responsável. 22 atividades-folha, cinco marcos, desvio final de +10 dias corridos. Hierarquia navegável, busca, filtro de status com ancestrais, escala mensal/semanal, baseline alternável, seleção e detalhes. O laboratório HTML é uma implementação independente; não constitui evidência de validação nativa; consulte os resultados acima.

Regressão Chromium 1440/768/390/320 px: hierarquia, filtros, datas, desvios, escala, baseline, seleção e reset aprovados. Ajustado overflow de um rótulo em 320 px e retestado 4/4. Sem requisições externas ou erros JS durante os testes. [Desktop](lab-preview.png) · [Mobile](lab-mobile.png).

## PORTFOLIO-GF-02 — Vitrine e laboratório premium

Nova apresentação de produto, laboratório antecipado na jornada, seis KPIs com escopos explícitos, visões rápidas, escalas diária/semanal/mensal, três temas HTML, foco na referência, marcadores de forecast e dependências ilustrativas opcionais. Os vínculos foram adicionados exclusivamente à demonstração pública; não constituem dados de origem nem validação das dependências nativas. O CSV original não fornece Actual; o laboratório não inventa datas realizadas. Capturas atualizadas do laboratório HTML em 1440 e 390 px, geradas no runner próprio; não são do visual nativo. Candidato nativo 0.1.0.27 permanece a referência de evidência, comercialização e AppSource pendentes.

## PORTFOLIO-GF-02B — Capturas premium

Regressão Chromium 1440/768/390/320 px aprovada ([CI 47896870579](https://github.com/Peruzini/bi-analytics-portfolio/actions/runs/47896870579)). Capturas desktop e mobile geradas por runner Windows próprio via WSL/Chromium sobre o commit público 716c2b9, com validação de KPIs, largura e ausência de erros JavaScript. Transferência com igualdade do Git blob SHA. [Desktop](lab-preview.png) · [Mobile](lab-mobile.png). Inspeção visual humana não registrada. SHA-256 desktop `6d113ccbea91c3ec43e0d82bcaf321e506754e2c338976eede978e640b551d11`; mobile `72ee5dd761fdeba0bce3a9109f0078ff3f5a1c73468050f402843c24bf6450d8`.

## PORTFOLIO-GF-03B1 — Hero comercial

Hero reposicionado como Executive Project Controls para Power BI, com benefícios de negócio, CTAs para demonstração e evidências, e captura real do laboratório HTML com recorte de prévia. Candidato funcional e comercialização em preparação explícitos. Preservados os scripts, o laboratório, os dados e as capturas existentes. Inspeção do novo Hero renderizado pendente de homologação; não implica disponibilidade comercial, certificação ou nova validação nativa.

## PORTFOLIO-GF-03B2 — Laboratório responsivo

Mobile até 720 px: KPIs em 3 colunas, busca e filtros essenciais visíveis, opções de visualização recolhíveis por padrão, visões rápidas compactas, instrução de rolagem explícita, coluna fixa proporcional e nomes em até duas linhas com título completo preservado. Foco temporal considera a largura da coluna fixa. Desktop mantém opções abertas. Não modifica os 27 registros, fórmulas, vínculos, temas ou semântica de indicadores. Capturas anteriores não representam esta revisão; atualizar após regressão e inspeção visual.

### GF-03B2-R1 — Regressão mobile

CI 47908660714: desktop 1440 e tablet 768 aprovados; falha em 390 px por clique em #lab-collapse invisível após interação com painel recolhível. Teste ajustado para abrir o painel e confirmar visibilidade antes de acionar controles avançados, preservando todas as verificações funcionais. Captura mobile com painel fechado. Nova execução pendente.

### GF-03B2-R2 — Causa raiz e persistência do painel

CI 47909187623: desktop e tablet aprovados, falha em #lab-expand invisível após recolher hierarquia em 390 px. Causa confirmada no código: inicialização do painel responsivo e registro do listener estavam dentro de render(), fechando o painel a cada atualização e acumulando listeners. Inicialização movida para o escopo de configuração executado uma vez, preservando a escolha do usuário durante renderizações e mantendo adaptação ao breakpoint. Regressão ampliada para testar persistência aberta e fechada, sem reabrir artificialmente entre ações consecutivas. Nova execução pendente.

### Homologação GF-03B2-R2

CI [47912324856](https://github.com/Peruzini/bi-analytics-portfolio/actions/runs/47912324856) aprovado em 1440/768/390/320 px, incluindo persistência do painel responsivo.

## PORTFOLIO-GF-03B3 — Capacidades e benefícios

Substituição das duas apresentações estáticas redundantes por seis capacidades vinculadas à decisão de negócio (EAP, prazo, execução, dependências, exploração e integração nativa), com cenário sintético +10 dias / 47% / 2 atrasadas e CTA para laboratório. Sem comparação não verificada com concorrentes, promessa de cálculo de caminho crítico, ROI ou disponibilidade comercial. Diferenças entre candidato nativo e demonstração HTML explícitas. Laboratório e demais seções preservados byte a byte, scripts intactos. Regressão ampliada para seção responsiva e consistência dos indicadores; renderização e publicação pendentes.

### Homologação GF-03B3

CI [47912875204](https://github.com/Peruzini/bi-analytics-portfolio/actions/runs/47912875204) concluído com sucesso.

## PORTFOLIO-GF-03B4 — Contato e oportunidades

Seção de contato com três jornadas (clientes, parceiros, recrutadores), sugestões de assunto, CTA para o LinkedIn profissional já publicado e âncora de perfil do portfólio. Acesso pelo menu e rodapé. Sem formulário, coleta de dados própria, mensagens automáticas, e-mail novo, preço ou promessa de disponibilidade; estágio comercial explicitado. Laboratório, scripts e dados preservados. Regressão ampliada para destinos e responsividade. Publicação e inspeção visual pendentes.

### GF-03B4-R1 e GF-03C — integração profissional

CI 47915004361 reportou overflow global em 768 px depois da inclusão de Contato no menu; hipótese principal: largura mínima da navegação. Reorganização da navegação em segunda linha no tablet, sem ocultar overflow global. Página principal agora apresenta GanttFlow como case autoral, elimina duplicação da captura do Hero, vincula competências a evidências e prioriza acesso aos demais cases. README principal alinhado. Testes da landing adicionados ao workflow existente, preservada regressão integral do laboratório. Homologação e capturas finais pendentes.

## PORTFOLIO-GF-03E — Reconciliação pré-publicação

CI [47915871580](https://github.com/Peruzini/bi-analytics-portfolio/actions/runs/47915871580) aprovou laboratório e página principal nas quatro resoluções. Integração com a atualização concorrente b956ef8 da main preserva integralmente o bloco de preço, links comerciais e três páginas legais, sem alterar valores ou política de comercialização. Nova regressão e capturas pendentes.

### GF-03E-R1 — revisão da captura

A execução hospedada 48102611484 foi cancelada durante instalação do Chromium; nenhum teste de regressão chegou a executar. Runner próprio 48102700200 gerou as três capturas sobre 38629bd. Inspeção das capturas identificou empilhamento dos controles avançados no desktop: substituído display:contents por linha flex explícita e adicionado critério de altura compacta. Nova captura e regressão exigidas.

### GF-03E — Capturas consolidadas

Regressão [48105901965](https://github.com/Peruzini/bi-analytics-portfolio/actions/runs/48105901965) aprovada; runner próprio [48105962196](https://github.com/Peruzini/vtt-scene-compiler/actions/runs/48105962196) gerou as capturas de laboratório desktop/mobile e Hero da página principal sobre 85b6d82. Inspeção visual das três imagens: controles desktop em duas linhas, painel mobile fechado, Hero com captura renovada e métricas preservadas. Títulos longos no mobile permanecem truncados em duas linhas, com texto integral no detalhe. Capturas HTML, não do visual nativo. Identidade dos três blobs conferida na transferência. [Manifesto de evidência](capture-evidence.json).
