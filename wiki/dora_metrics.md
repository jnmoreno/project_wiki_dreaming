# DORA Metrics (DevOps Research and Assessment)

As **DORA Metrics** são o padrão da indústria para medir o desempenho de entrega de software e a estabilidade operacional de equipes de engenharia, fruto de anos de pesquisa empírica liderada pelo Google Cloud (fonte: dora_metrics.md). Elas provam que **velocidade e estabilidade não são forças opostas**, mas sim complementares.

## 1. As 4 Métricas Principais

### Métricas de Velocidade (Throughput)
1. **Deployment Frequency (Frequência de Deploy):**
   - *O que mede:* Com que frequência a organização realiza deploys bem-sucedidos em produção (fonte: dora_metrics.md).
   - *O que indica:* Tamanho dos lotes de entrega (lotes menores reduzem risco) e maturidade da automação de CI/CD (fonte: dora_metrics.md).
2. **Lead Time for Changes (Tempo de Espera para Mudanças):**
   - *O que mede:* O tempo decorrido desde o *commit* do código até sua execução com sucesso em produção (fonte: dora_metrics.md).
   - *O que indica:* Eficiência do fluxo de revisão de código (Code Review), execução de [[automacao_de_testes]] e processos de aprovação (fonte: dora_metrics.md).

### Métricas de Estabilidade (Stability)
3. **Change Failure Rate (Taxa de Falha de Mudanças — CFR):**
   - *O que mede:* O percentual de deploys em produção que resultam em degradação do serviço e exigem remediação imediata (rollback, hotfix ou patch) (fonte: dora_metrics.md).
   - *O que indica:* Qualidade real dos testes automatizados e eficácia dos *Quality Gates* antes da produção (fonte: dora_metrics.md).
4. **Time to Restore Service (Tempo para Restaurar o Serviço / MTTR):**
   - *O que mede:* Quanto tempo leva para recuperar o serviço quando ocorre um incidente ou falha em produção (fonte: dora_metrics.md).
   - *O que indica:* Capacidade de observabilidade, automação de rollback e resiliência da arquitetura (fonte: dora_metrics.md).

*(Nota: Nos relatórios mais recentes do DORA, também foi incorporada a **Reliability / Confiabilidade** operacional baseada no cumprimento de SLOs — Service Level Objectives) (fonte: dora_metrics.md).*

## 2. Níveis de Desempenho (Benchmarks DORA)

| Métrica | Elite | High (Alto) | Medium (Médio) | Low (Baixo) |
| :--- | :--- | :--- | :--- | :--- |
| **Deployment Frequency** | Sob demanda (vários por dia) | Entre 1x/dia e 1x/semana | Entre 1x/semana e 1x/mês | Entre 1x/mês e 1x/6 meses |
| **Lead Time for Changes** | Menos de 1 hora | Entre 1 dia e 1 semana | Entre 1 semana e 1 mês | Entre 1 mês e 6 meses |
| **Change Failure Rate** | 0% a 15% | 16% a 30% | 16% a 30% | 46% a 60% |
| **Time to Restore Service** | Menos de 1 hora | Menos de 1 dia | Entre 1 dia e 1 semana | Mais de 6 meses |

*(Fonte dos benchmarks: dora_metrics.md)*

## 3. Relação Direta com Engenharia de Qualidade (QE)
- **[[automacao_de_testes]] Rápida:** Reduz diretamente o *Lead Time for Changes* ao eliminar ciclos manuais de regressão de dias (fonte: dora_metrics.md).
- **Testes de Contrato e Integração Confiáveis:** Mantêm a *Change Failure Rate* abaixo de 15% mesmo com múltiplos deploys diários, aplicando conceitos de [[tecnicas_de_testes_de_software]] (fonte: dora_metrics.md).
- **Observabilidade + Rollback Automatizado:** Derrubam o *Time to Restore Service* para minutos, tornando os deploys seguros e rotineiros (fonte: dora_metrics.md).