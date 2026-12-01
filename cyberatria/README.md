# Cyber Átria — Vitrine de arquitetura

Página pública estática de portfólio, independente do robô privado. Apresenta seis módulos, tecnologias, responsabilidades e evidências históricas auditadas. Nenhuma coleta de rede, credencial, dado de cliente ou código do robô é disponibilizado.

[Visualizar a captura](preview.png)

[Site](https://peruzini.github.io/bi-analytics-portfolio/cyberatria/)

Baseline documentado: MVP-12-D, commit e8520eb de 13/10/2026; CI offline 264 testes aprovados; piloto inicial histórico 6/6 concluídos, zero erros. Fila automática local implementada e testada offline; agendamento contínuo e integração automática CRM não confirmados. MVP-12-E permanece fora da main auditada.

Validação da vitrine: Chromium desktop, tablet e celular (1440, 768, 390 e 320 px), seis módulos interativos em cada resolução, sem overflow ou erros JavaScript. Captura real desktop.

## EXP-01C — Demonstração operacional

Simulador estático, executado exclusivamente na memória do navegador. Seis registros fictícios, cinco etapas controladas pelo visitante, quatro elegíveis, dois retidos e quatro pendentes de revisão humana. Exportação JSON sintética e reinicialização. Nenhuma conexão com o robô, consulta externa ou persistência real.

Evidências visuais: [desktop](demo-preview.png) e [mobile](demo-mobile.png).

Validação Chromium: 1440, 768, 390 e 320 px; 20 combinações etapa/resolução, quatro exportações e quatro reinicializações; sem erros JavaScript, overflow da página ou requisições externas durante o teste.

## EXP-01D — Case profissional

[Case completo](CASE.md) e [captura da seção](case-preview.png). Contexto de negócio, solução, decisões de engenharia, aprendizado do piloto, resultados históricos e limites. Sem alegações de ganho financeiro ou de produtividade não medidos.

Regressão Chromium: 1440, 768, 390 e 320 px; seção de case, navegação, arquitetura e demonstração aprovadas sem overflow ou erros JavaScript.

## EXP-01E — Integração à vitrine

A página inicial preserva os seis cases analíticos, os vinte dashboards e seus filtros. Cyber Átria inaugura a seção independente Software Engineering & Automation. A prévia é recortada da captura real da demonstração sintética.

Regressão Chromium em 1440, 768, 390 e 320 px: seis cards analíticos, filtros, seção de software, imagem e navegação ao case aprovados. [Captura da integração](../assets/showcase/software-section.png).
