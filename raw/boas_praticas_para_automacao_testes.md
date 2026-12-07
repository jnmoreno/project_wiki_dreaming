# Boas Práticas para Automação de Testes

Automação de testes é desenvolvimento de software. Se tratada sem rigor de engenharia, transforma-se rapidamente em um passivo caro e não confiável.

## 1. Princípios Fundamentais (FIRST)
Todo teste automatizado (especialmente unitário e de integração) deve ser:
- **F — Fast (Rápido):** Deve rodar em milissegundos ou poucos segundos.
- **I — Independent / Isolated (Independente):** Um teste nunca deve depender da execução ou do estado deixado por outro teste. Deve poder rodar em qualquer ordem ou em paralelo.
- **R — Repeatable (Repetível):** Deve produzir o mesmo resultado em qualquer ambiente (máquina local, container Docker, servidor de CI) e em qualquer data/hora.
- **S — Self-Validating (Autovalidável):** O resultado deve ser binário (`Pass` ou `Fail`) por meio de asserções claras, sem exigir inspeção manual de logs.
- **T — Timely (Oportuno):** Escrito junto com o código de produção, não meses depois como dívida técnica.

## 2. Padrões de Arquitetura e Design de Código de Teste
- **Padrão AAA (Arrange, Act, Assert) / Given-When-Then:**
  - *Arrange:* Prepara os dados e pré-condições.
  - *Act:* Executa a ação única sendo testada.
  - *Assert:* Verifica o resultado esperado.
- **Page Object Model (POM) & Screenplay Pattern:**
  - Isola os seletores de interface (CSS/XPath/TestIDs) da lógica dos cenários de teste, evitando que uma simples alteração visual quebre dezenas de arquivos de teste.
- **Uso de Seletores Resilientes:**
  - Priorizar atributos dedicados (`data-testid`, `role`, `aria-label`) em vez de seletores frágeis baseados em classes de estilo CSS ou estrutura hierárquica profunda do DOM.

## 3. Gerenciamento de Dados e Ambiente
- **Isolamento de Massa de Dados:** Criar e limpar os próprios dados via API ou banco antes/depois do teste (*Setup/Teardown* ou transações com rollback), evitando bancos compartilhados poluídos.
- **Eliminação de Esperas Fixas (`sleep`):** Nunca usar `Thread.sleep(5000)`. Utilizar esperas explícitas e condicionais (*Explicit Waits*) que aguardam um elemento ou resposta de rede ficar pronto.
- **Uso Inteligente de Dublês de Teste (Test Doubles):**
  - *Stubs/Mocks* para isolar dependências externas lentas ou pagas em testes unitários, combinados com *Testcontainers* (bancos reais efêmeros em Docker) nos testes de integração.

## 4. Quarentena e Manutenção Contínua
- Testes *flaky* identificados devem ser movidos imediatamente para uma suíte de quarentena com ticket de correção prioritário, impedindo que o time se acostume a ignorar falhas no CI.