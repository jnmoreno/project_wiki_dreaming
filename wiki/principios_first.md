# Princípios FIRST

Os princípios FIRST constituem diretrizes fundamentais para o design de testes automatizados, especialmente nos níveis de unidade e integração (fonte: boas_praticas_para_automacao_testes.md). Eles são essenciais para manter a qualidade dentro da [[automacao_de_testes]] e influenciam diretamente a eficiência medida nas [[dora_metrics]].

## Componentes do FIRST
- **F — Fast (Rápido):** O teste deve rodar em milissegundos ou poucos segundos.
- **I — Independent / Isolated (Independente):** O teste não deve depender do estado ou da execução prévia de outros testes, permitindo execução paralela e em qualquer ordem.
- **R — Repeatable (Repetível):** O teste deve apresentar resultados idênticos independentemente do ambiente (máquina local, contêiner Docker, CI) ou horário de execução.
- **S — Self-Validating (Autovalidável):** O resultado deve ser estritamente binário (`Pass` ou `Fail`), baseado em asserções claras e sem necessidade de conferência manual de logs.
- **T — Timely (Oportuno):** O teste deve ser implementado em conjunto com o código de produção, evitando o acúmulo de débito técnico.

(fonte: boas_praticas_para_automacao_testes.md)