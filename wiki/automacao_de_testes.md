# Automação de Testes

A automação de testes deve ser tratada com o mesmo rigor de engenharia do desenvolvimento de software, sob o rigor de se tornar um passivo técnico caro e não confiável (fonte: boas_praticas_para_automacao_testes.md). Práticas sólidas de automação sustentam as [[dora_metrics]], permitindo entregas rápidas e estáveis.

## Princípios Fundamentais
A base para a construção de testes eficazes apoia-se nas diretrizes descritas pelos [[principios_first]], garantindo testes rápidos, isolados, repetíveis, autovalidáveis e oportunos (fonte: boas_praticas_para_automacao_testes.md).

## Padrões de Arquitetura e Design de Código
Para assegurar a manutenibilidade do código de teste, recomenda-se adotar padrões estabelecidos (fonte: boas_praticas_para_automacao_testes.md):
- **Padrão AAA (Arrange, Act, Assert) / Given-When-Then:**
  - *Arrange:* Configuração de pré-condições e dados.
  - *Act:* Execução da ação a ser testada.
  - *Assert:* Verificação do resultado esperado.
- **Page Object Model (POM) e Screenplay Pattern:** Padrões que isolam a lógica dos cenários de teste dos seletores de interface (como CSS, XPath ou TestIDs), prevenindo que alterações visuais quebrem múltiplos testes.
- **Seletores Resilientes:** Priorização de atributos dedicados (como `data-testid`, `role`, `aria-label`) em detrimento de classes CSS frágeis ou árvores DOM profundas.

## Gerenciamento de Dados e Ambiente
A confiabilidade da execução depende de ambientes controlados (fonte: boas_praticas_para_automacao_testes.md):
- **Isolamento de Massa de Dados:** Uso de rotinas de *setup* e *teardown* (ou transações com rollback) via API ou banco para criar e limpar dados próprios, evitando bancos compartilhados e poluídos.
- **Eliminação de Esperas Fixas:** Proibição de comandos de pausa incondicional (como `Thread.sleep`), priorizando esperas explícitas e condicionais (*Explicit Waits*) atreladas a elementos ou respostas de rede.
- **Uso Inteligente de Dublês de Teste (*Test Doubles*):** Adoção de *Stubs* e *Mocks* para dependências externas lentas ou de custo em testes unitários, além do uso de ferramentas como *Testcontainers* para instanciar bancos reais efêmeros via Docker em testes de integração.

## Quarentena e Manutenção Contínua
Testes intermitentes (*flaky tests*) devem ser retirados da esteira principal e movidos imediatamente para uma suíte de quarentena com abertura prioritária de chamado de correção, prevenindo que o time normalize falhas na integração contínua (CI) (fonte: boas_praticas_para_automacao_testes.md).

Além da estruturação e execução automatizada, a qualidade depende diretamente da aplicação de [[tecnicas_de_testes_de_software]] para a concepção sistemática dos cenários.