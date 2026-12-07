# Estratégia de Testes de Software

Uma estratégia de testes define **o quê, como, quando e por quem** será testado, equilibrando velocidade de entrega, custo de manutenção e nível de confiança (fonte: estrategia_de_testes.md).

## 1. Modelos de Distribuição de Testes
### Pirâmide de Testes (Mike Cohn)
- **Base — Testes Unitários (~70%):** Rápidos (milissegundos), isolados, baratos de manter. Validam funções, classes e regras de negócio puras (fonte: estrategia_de_testes.md).
- **Meio — Testes de Integração e API (~20%):** Validam a comunicação entre módulos, bancos de dados, filas de mensageria e contratos de serviços (fonte: estrategia_de_testes.md).
- **Topo — Testes End-to-End / UI (~10%):** Simulam a jornada real do usuário pelo navegador ou aplicativo. São lentos, caros e mais propensos a instabilidade (*flakiness*) (fonte: estrategia_de_testes.md).

### Troféu de Testes (Kent C. Dodds — Foco em Aplicações Modernas)
Prioriza **Testes de Integração** como a maior camada de retorno sobre investimento (ROI), apoiados por análise estática (linters/tipagem), testes unitários pontuais e poucos testes E2E críticos (fonte: estrategia_de_testes.md).

## 2. Shift-Left vs. Shift-Right Testing
- **Shift-Left (Testar Cedo):**
  - Revisão de histórias e critérios de aceite (*Three Amigos*: Dev, QA, PO) antes de escrever código (fonte: estrategia_de_testes.md).
  - Desenvolvimento guiado por testes (TDD) e comportamento (BDD) (fonte: estrategia_de_testes.md).
  - Análise estática de código (SAST, SonarQube) diretamente no Pull Request (fonte: estrategia_de_testes.md).
- **Shift-Right (Testar em Produção com Segurança):**
  - *Canary Releases* e *Blue/Green Deployments* (fonte: estrategia_de_testes.md).
  - *Feature Flags* para ativação gradual (fonte: estrategia_de_testes.md).
  - Monitoramento sintético, observabilidade (logs, métricas, traces) e Engenharia do Caos (fonte: estrategia_de_testes.md).

## 3. Tipos de Testes na Estratégia
- **Funcionais:** Unitário, Integração, Contrato (ex.: Pact), Sistema, Regressão, Smoke Test (verificação rápida pós-deploy) e Sanity Test (fonte: estrategia_de_testes.md).
- **Não-Funcionais:**
  - *Performance:* Carga (Load), Estresse (Stress), Pico (Spike) e Resistência (Soak) (fonte: estrategia_de_testes.md).
  - *Segurança:* DAST, análise de dependências (SCA) e testes de invasão (fonte: estrategia_de_testes.md).
  - *Acessibilidade:* Conformidade com diretrizes WCAG (fonte: estrategia_de_testes.md).

## 4. Critérios de Entrada e Saída (Quality Gates)
- **Definition of Ready (DoR):** Requisitos claros, cenários de aceite definidos e ambientes disponíveis (fonte: estrategia_de_testes.md).
- **Quality Gates no CI/CD:** Bloqueio automático de merge caso testes unitários falhem, cobertura mínima de código novo caia abaixo do acordado ou vulnerabilidades críticas sejam detectadas (fonte: estrategia_de_testes.md).

A aplicação de uma estratégia sólida conecta-se diretamente com boas práticas de [[automacao_de_testes]], aplicação de [[tecnicas_de_testes_de_software]] e o alcance de excelência nas [[dora_metrics]].