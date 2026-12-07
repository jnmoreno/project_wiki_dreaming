# Técnicas de Testes de Software

As técnicas de design de testes permitem criar casos de teste de forma sistemática e científica, maximizando a descoberta de defeitos com o menor número possível de execuções (fonte: tecnicas_de_testes_de_software.md). Elas complementam a [[automacao_de_testes]] ao fornecer embasamento para a criação de cenários robustos e impactam diretamente a estabilidade medida pelas [[dora_metrics]].

## 1. Técnicas Caixa-Preta (Baseadas em Especificação)
Avaliam o comportamento externo do sistema sem conhecer sua estrutura interna ou código-fonte (fonte: tecnicas_de_testes_de_software.md).

- **Particionamento de Equivalência:** Divide os dados de entrada em grupos (partições) que devem ser tratados da mesma forma pelo sistema. Se um valor da partição funciona, assume-se que todos funcionam.
  - *Exemplo:* Campo idade válida entre 18 e 65 anos $
ightarrow$ Partição inválida 1 ($<18$), Partição válida ($18..65$), Partição inválida 2 ($>65$).
- **Análise de Valor Limite (Boundary Value Analysis):** Foca nas fronteiras entre as partições de equivalência, onde historicamente ocorrem mais erros de lógica (`<` vs `<=`).
  - *Exemplo:* Para o intervalo $18..65$, testa-se os valores: `17`, `18`, `19` e `64`, `65`, `66`.
- **Tabela de Decisão:** Mapeia combinações complexas de regras de negócio (condições) e suas respectivas ações esperadas, garantindo que nenhuma combinação lógica seja esquecida.
- **Transição de Estados:** Modela sistemas cujo comportamento depende de seu estado atual e de eventos anteriores (ex.: status de um pedido: *Criado $
ightarrow$ Pago $
ightarrow$ Enviado $
ightarrow$ Entregue / Cancelado*).
- **Teste Pareado (Pairwise / All-Pairs):** Técnica combinatória que testa todas as combinações possíveis de pares de parâmetros, reduzindo drasticamente explosões combinatórias de configuração (ex.: SO $	imes$ Navegador $	imes$ Tipo de Usuário).

## 2. Técnicas Caixa-Branca (Baseadas na Estrutura)
Utilizam o conhecimento interno do código, arquitetura e fluxos de controle para medir e guiar a cobertura (fonte: tecnicas_de_testes_de_software.md).

- **Cobertura de Instruções (Statement Coverage):** Percentual de linhas executáveis do código que foram percorridas pelos testes.
- **Cobertura de Decisão / Ramos (Branch Coverage):** Garante que cada condição lógica (`if/else`, `switch`) tenha sido avaliada tanto como `True` quanto como `False`.
- **Cobertura de Condição Múltipla (MC/DC):** Exige que cada sub-condição dentro de uma expressão booleana composta afete independentemente o resultado final (padrão em sistemas críticos como aviação e saúde).

## 3. Técnicas Baseadas na Experiência
- **Teste Exploratório:** Aprendizado simultâneo, design e execução de testes guiados por *charters* (missões com tempo definido / *Time-boxed*) (fonte: tecnicas_de_testes_de_software.md).
- **Suposição de Erro (Error Guessing):** Uso da intuição e histórico de falhas passadas para atacar pontos frágeis (ex.: caracteres especiais, campos nulos, concorrência, fuso horário) (fonte: tecnicas_de_testes_de_software.md).