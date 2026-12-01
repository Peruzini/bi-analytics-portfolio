# Análise Comercial — Retail Intelligence

Vitrine HTML interativa de BI, construída sobre os CSVs tratados versionados de 2025. Dados 100% sintéticos.

## Galeria

### 01 — Visão Executiva
[![Visão Executiva](gallery/executiva.png)](gallery/executiva.png)

### 02 — Lojas & Categorias
[![Lojas e Categorias](gallery/lojas.png)](gallery/lojas.png)

### 03 — Vendedores
[![Vendedores](gallery/vendedores.png)](gallery/vendedores.png)

## Execução local

Na raiz do repositório, execute python -m http.server 8081 --bind 127.0.0.1 e abra http://127.0.0.1:8081/labs/comercial/.

Filtros de período, estado, loja, categoria e vendedor; exportação CSV em centavos. Receita líquida de R$ 450.903,00, lucro bruto de R$ 179.268,00, margem ponderada de 39,76% e ticket de R$ 399,38, conciliados com 1.129 pedidos válidos.

Renderização em Chromium: 9 combinações de página e resolução (1440, 390, 320 px), filtros, limpeza, seleção de categoria e exportação conferidos. Capturas reais do HTML, não do Power BI. Margem bruta não é lucro líquido; volume de vendas não mede produtividade individual. Sem implantação pública ou alteração PBIP.

[Documentação técnica](../../projetos/analise-comercial/README.md).
