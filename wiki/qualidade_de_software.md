# Qualidade de Software

A qualidade de software vai muito além da ausência de bugs, sendo estruturada sob a norma **ISO/IEC 25010** e fundamentada na evolução da cultura de engenharia (fonte: qualidade_de_software.md). Na engenharia de software moderna, qualidade não significa a ausência absoluta de defeitos — o que é economicamente e tecnicamente inviável em sistemas complexos —, mas sim a gestão consciente e mensurável dos riscos que podem comprometer o negócio, o usuário ou a operação (fonte: qualidade_gestao_risco.md).

Como testar exaustivamente todas as combinações possíveis de um sistema é impossível devido à explosão combinatória de estados, entradas e integrações, o papel da Engenharia de Qualidade é responder continuamente a duas perguntas centrais: onde o sistema tem maior probabilidade de falhar (risco técnico) e qual é o impacto financeiro, reputacional ou regulatório se essa falha ocorrer em produção (fonte: qualidade_gestao_risco.md).

A gestão de risco atua como o fio condutor que unifica os pilares da engenharia de qualidade: conecta-se diretamente à [[estrategia_de_testes]] ao definir como cada camada da pirâmide será empregada para neutralizar riscos específicos; conversa com as [[metricas_de_testes_e_qualidade]] por meio de indicadores como a Taxa de Escape de Defeitos (*Defect Escape Rate*), que evidencia se os riscos críticos estão sendo efetivamente contidos antes de chegarem ao ambiente produtivo; e equilibra velocidade e segurança junto às [[dora_metrics]], onde um *Change Failure Rate* (CFR) baixo aliado a um *Mean Time to Recovery* (MTTR) reduzido comprova que a organização gerencia o risco tanto pela prevenção técnica quanto pela capacidade ágil de recuperação diante de falhas (fonte: risk_metrics.md).

## Classificação de Riscos em Engenharia
Para priorizar esforços de verificação, validação e observabilidade, os riscos devem ser classificados em quatro dimensões principais (fonte: gestao_risco.md):
1. **Riscos de Negócio e Produto:** Envolvem funcionalidades críticas de receita como checkout, pagamentos e perda de clientes por degradação de experiência (fonte: gestao_risco.md).
2. **Riscos Técnicos e Arquiteturais:** Incluem acoplamento elevado, dependências externas instáveis, gargalos de concorrência e débito técnico em componentes centrais (fonte: gestao_risco.md).
3. **Riscos de Segurança e Conformidade Regulatória:** Abarcam vazamento de dados sensíveis sob a LGPD, falhas de autenticação e quebra de trilhas de auditoria (fonte: gestao_risco.md).
4. **Riscos Operacionais e de Infraestrutura:** Referem-se à indisponibilidade em picos de tráfego, falhas em migrações de banco de dados e ausência de planos de rollback ou observabilidade em produção (fonte: gestao_risco.md).

## Matriz de Risco e Estratégia de Mitigação
A priorização de testes e controles de qualidade deve ser guiada pelo nível de exposição ao risco, calculado pelo cruzamento entre a probabilidade de ocorrência e o impacto no negócio (fonte: matriz_risco.md):
- **Risco Crítico (Alta probabilidade e alto impacto):** Aplicam-se testes automatizados bloqueantes no CI/CD, testes de contrato, testes de carga, *feature flags*, *canary release* e revisão obrigatória por pares (fonte: matriz_risco.md).
- **Risco Alto (Baixa probabilidade com alto impacto ou vice-versa):** Exige-se cobertura robusta de integração, monitoramento sintético em produção, alertas automatizados e plano de *rollback* testado (fonte: matriz_risco.md).
- **Risco Médio (Probabilidade e impacto moderados):** Adotam-se testes de unidade e de componentes nos fluxos principais com regressão automatizada periódica (fonte: matriz_risco.md).
- **Risco Baixo (Baixa probabilidade e baixo impacto):** Realiza-se apenas verificação leve ou exploratória pontual, aceitando o risco residual sob monitoramento de logs (fonte: matriz_risco.md).

O **Teste Baseado em Risco (RBT)** aplica essa matriz diretamente no ciclo de vida de desenvolvimento de software em quatro frentes contínuas (fonte: risk_based_testign.md):
1. **Shift-Left:** Prevenção arquitetural e identificação de riscos no refinamento e design via *Threat Modeling*, revisão de contratos de API e critérios de aceite orientados a falhas (fonte: risk_based_testign.md).
2. **Alocação Proporcional de Automação:** Concentração de testes profundos nos fluxos de risco crítico e alto, em vez de buscar metas genéricas de cobertura em tudo (fonte: risk_based_testign.md).
3. **Shift-Right e Progressive Delivery:** Mitigação em produção com *feature toggles*, *blue/green deployment* e *canary releases* para limitar o raio de explosão (fonte: risk_based_testign.md).
4. **Calibração Pós-Incidente:** Retroalimentação da matriz de risco a cada falha em produção ou bug escapado para reajustar probabilidades e fortalecer a suíte de regressão (fonte: risk_based_testign.md).

## 1. Dimensões da Qualidade (ISO/IEC 25010)
- **Qualidade do Produto:** Grau em que o sistema satisfaz as necessidades declaradas e implícitas de seus usuários (fonte: qualidade_de_software.md).
- **Qualidade em Uso:** Impacto gerado pelo sistema em um contexto específico de uso (eficácia, eficiência, satisfação e ausência de riscos) (fonte: qualidade_de_software.md).

### Os 8 Pilares da ISO/IEC 25010
1. **Adequação Funcional:** Completude e correção das funções (fonte: qualidade_de_software.md).
2. **Eficiência de Desempenho:** Tempo de resposta, vazão (*throughput*) e consumo de recursos (fonte: qualidade_de_software.md).
3. **Compatibilidade:** Capacidade de coexistir e inter operar com outros sistemas (fonte: qualidade_de_software.md).
4. **Usabilidade:** Facilidade de aprendizado, operação e acessibilidade (fonte: qualidade_de_software.md).
5. **Confiabilidade:** Maturidade, disponibilidade (*uptime*) e tolerância a falhas (fonte: qualidade_de_software.md).
6. **Segurança:** Confidencialidade, integridade e rastreabilidade (fonte: qualidade_de_software.md).
7. **Manutenibilidade:** Modularidade, reusabilidade e testabilidade — fortemente ligada à [[automacao_de_testes]] e [[estrategia_de_testes]] (fonte: qualidade_de_software.md).
8. **Portabilidade:** Adaptabilidade a diferentes ambientes (fonte: qualidade_de_software.md).

## 2. Evolução: QA Tradicional vs. Quality Engineering (QE)
- **QA Tradicional:** Focado em detectar defeitos no final do ciclo, agindo como um *gatekeeper* (fonte: qualidade_de_software.md).
- **QE Moderno:** Responsabilidade compartilhada de todo o time, integrando práticas de [[estrategia_de_testes]] com [[dora_metrics]] para prevenir falhas e acelerar entregas seguras via abordagem [[estrategia_de_testes#2.-shift-left-vs.-shift-right-testing|Shift-Left e Shift-Right]] (fonte: qualidade_de_software.md).

## 3. Custo da Falha (Regra 1-10-100)
O custo de correção de defeitos aumenta exponencialmente ao longo do ciclo de desenvolvimento, justificando a adoção precoce de [[tecnicas_de_testes_de_software]] e [[principios_first]] (fonte: qualidade_de_software.md):
- **Requisitos/Design:** Custo $1\times$ (fonte: qualidade_de_software.md).
- **Desenvolvimento/Testes:** Custo $10\times$ (fonte: qualidade_de_software.md).
- **Produção:** Custo $100\times$, impactando diretamente a estabilidade medida nas [[dora_metrics]] (fonte: qualidade_de_software.md).

## Histórico / Obsoleto
- *Nota anterior:* A qualidade era tratada majoritariamente como ausência de bugs e validação funcional tardia na ponta do ciclo (QA Tradicional).