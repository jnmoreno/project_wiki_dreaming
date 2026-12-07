# Métricas de Testes e Qualidade

Métricas servem para guiar decisões de engenharia e identificar gargalos, nunca para punir indivíduos (fonte: metricas_de_testes_e_qualidade.md). Métricas mal escolhidas (como "quantidade de bugs reportados por QA" ou "número de casos de teste escritos") geram incentivos perversos (fonte: metricas_de_testes_e_qualidade.md).

## 1. Métricas de Eficiência e Eficácia dos Testes
- **Defect Removal Efficiency (DRE — Eficiência de Remoção de Defeitos):**
  $$\text{DRE} = \left( \frac{\text{Defeitos encontrados antes do deploy}}{\text{Defeitos antes do deploy} + \text{Defeitos encontrados em produção}} \right) \times 100$$
  - *Objetivo:* Valores acima de **95%** indicam alta eficácia do processo de verificação antes da entrega (fonte: metricas_de_testes_e_qualidade.md). Essa métrica impacta diretamente a estabilidade avaliada nas [[dora_metrics]].
- **Defect Escape Rate (Taxa de Escape de Defeitos):**
  - Percentual de bugs que passaram pelos testes e chegaram ao usuário final. Mede diretamente a eficácia da suíte de regressão (fonte: metricas_de_testes_e_qualidade.md).
- **Densidade de Defeitos:**
  $$\text{Densidade} = \frac{\text{Total de Defeitos}}{\text{Tamanho do Módulo (KLOC ou Story Points)}}$$
  - Ajuda a identificar módulos críticos ("hotspots") com alta dívida técnica que exigem refatoração (fonte: metricas_de_testes_e_qualidade.md).

## 2. Métricas de Execução e Confiabilidade da Suíte
- **Flaky Test Rate (Taxa de Testes Instáveis):**
  - Percentual de testes que ora passam, ora falham sem alteração no código. Taxas acima de **1% a 2%** corroem a confiança do time no pipeline CI/CD (fonte: metricas_de_testes_e_qualidade.md), exigindo quarentena conforme abordado em [[automacao_de_testes]].
- **Tempo de Feedback do Pipeline (Build & Test Duration):**
  - Tempo total entre a abertura de um Pull Request e o resultado final da suíte automatizada. Idealmente deve ser inferior a **10–15 minutos** para não travar o fluxo dos desenvolvedores (fonte: metricas_de_testes_e_qualidade.md).
- **Cobertura de Código vs. Mutation Score:**
  - **Code Coverage:** Mostra apenas quais linhas foram *executadas* (pode gerar falsa sensação de segurança se não houver boas asserções) (fonte: metricas_de_testes_e_qualidade.md).
  - **Mutation Testing Score:** Injeta pequenas falhas propositais (mutantes) no código para verificar se os testes realmente falham. Mede a **qualidade real das asserções** (fonte: metricas_de_testes_e_qualidade.md).

## 3. Métricas de Gestão de Incidentes
- **MTTD (Mean Time to Detect):** Tempo médio para detectar uma falha em produção (fonte: metricas_de_testes_e_qualidade.md).
- **MTTR (Mean Time to Restore/Recover):** Tempo médio para restaurar o serviço após um incidente (fonte: metricas_de_testes_e_qualidade.md), complementando as [[dora_metrics]].