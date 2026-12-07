# Qualidade de Software (Software Quality)

## 1. Conceito Fundamental
Qualidade de software vai muito além da ausência de bugs. Segundo a norma **ISO/IEC 25010**, a qualidade é dividida em duas dimensões principais:
- **Qualidade do Produto:** O grau em que o sistema satisfaz as necessidades declaradas e implícitas de seus usuários (funcionalidade, desempenho, segurança, usabilidade).
- **Qualidade em Uso:** O impacto que o sistema gera quando utilizado em um contexto específico (eficácia, eficiência, satisfação e ausência de riscos econômicos ou operacionais).

## 2. Os 8 Pilares da ISO/IEC 25010
1. **Adequação Funcional:** O software faz o que deve fazer com completude e correção.
2. **Eficiência de Desempenho:** Tempo de resposta, vazão (throughput) e consumo de recursos (CPU, memória, rede).
3. **Compatibilidade:** Capacidade de coexistir e trocar informações com outros sistemas (interoperabilidade).
4. **Usabilidade:** Facilidade de aprendizado, operação, acessibilidade e proteção contra erros do usuário.
5. **Confiabilidade:** Maturidade, disponibilidade (uptime), tolerância a falhas e recuperabilidade.
6. **Segurança:** Confidencialidade, integridade, não-repúdio, autenticidade e rastreabilidade.
7. **Manutenibilidade:** Modularidade, reusabilidade, analisabilidade, modificabilidade e testabilidade.
8. **Portabilidade:** Adaptabilidade a diferentes ambientes, facilidade de instalação e substituição.

## 3. Evolução da Cultura de Qualidade
- **QA Tradicional (Quality Assurance):** Focado em detectar defeitos no final do ciclo de desenvolvimento (fase de testes antes do deploy). Atua como um "portão" (gatekeeper).
- **QE Moderno (Quality Engineering):** A qualidade é responsabilidade compartilhada de todo o time desde a concepção (*Shift-Left Testing*) até o monitoramento em produção (*Shift-Right Testing*). O foco deixa de ser apenas "encontrar bugs" e passa a ser **prevenir falhas e acelerar entregas seguras**.

## 4. Custo da Falha ao Longo do Ciclo (Regra 1-10-100)
- **Corrigir na fase de Requisitos/Design:** Custo $1\times$.
- **Corrigir durante o Desenvolvimento/Testes:** Custo $10\times$.
- **Corrigir em Produção (após incidente):** Custo $100\times$ (envolve hotfix emergencial, perda de receita, dano à reputação e SLA).