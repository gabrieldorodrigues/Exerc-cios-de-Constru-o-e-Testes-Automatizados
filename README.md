# Exercícios de Construção e Testes Automatizados

Este repositório contém exercícios práticos completos para aprender diferentes tipos de testes automatizados, desde testes unitários até pipelines CI/CD completos com análises de performance e segurança.

## 🎯 Objetivos dos Exercícios

Estes exercícios foram criados para ensinar de forma prática:

- **Pirâmide de Testes**: Implementação correta de diferentes níveis de teste
- **Qualidade de Código**: Técnicas para manter código testável e confiável
- **Automação Completa**: Do desenvolvimento ao deploy automático
- **DevOps e CI/CD**: Integração e entrega contínuas
- **Segurança**: Análise de vulnerabilidades e código seguro
- **Performance**: Testes de carga e otimização

## 📁 Estrutura do Projeto

```
Exercícios de Construção e Testes Automatizados/
├── README.md                           # Este arquivo
├── requirements.txt                    # Dependências Python globais
│
├── exercicio1-testes-unitarios/        # 🧪 Base da pirâmide de testes
│   ├── calculadora.py                  # Funções para testar
│   ├── test_calculadora.py            # Testes unitários completos
│   └── README.md                       # Guia detalhado
│
├── exercicio2-testes-integracao/       # 🔗 Testes de integração
│   ├── servico.py                      # Serviços e banco de dados
│   ├── test_servico.py                # Testes de integração
│   └── README.md                       # Instruções e conceitos
│
├── exercicio3-testes-e2e/             # 🌐 Testes end-to-end
│   ├── package.json                    # Configuração Node.js
│   ├── cypress.config.js              # Configuração Cypress
│   ├── cypress/                        # Testes E2E
│   │   ├── e2e/                       # Specs de teste
│   │   ├── support/                   # Comandos customizados
│   │   └── fixtures/                  # Dados de teste
│   └── README.md                       # Guia completo Cypress
│
├── exercicio4-ci-cd/                  # 🚀 Pipeline CI/CD
│   ├── .github/workflows/             # GitHub Actions
│   │   ├── ci.yml                     # Pipeline principal
│   │   ├── pr-validation.yml          # Validação de PRs
│   │   └── nightly.yml                # Testes noturnos
│   ├── pyproject.toml                 # Configuração projeto
│   ├── run-pipeline.sh                # Script Linux/Mac
│   ├── run-pipeline.bat               # Script Windows
│   └── README.md                       # Guia CI/CD completo
│
└── exercicio5-performance-seguranca/  # ⚡🔒 Performance e Segurança
    ├── locustfile.py                   # Testes de carga Locust
    ├── teste_performance_local.py     # Testes locais
    ├── security_analyzer.py           # Análise de segurança
    ├── codigo_vulneravel.py           # Exemplos de vulnerabilidades
    ├── security-reports/              # Relatórios (gerado)
    └── README.md                       # Guia performance/segurança
```

## 🚀 Como Começar

### 1. Configuração Inicial

```bash
# Clone ou download do projeto
cd "Exercícios de Construção e Testes Automatizados"

# Instale dependências Python globais
pip install -r requirements.txt

# Para exercício 3 (E2E), instale Node.js dependencies
cd exercicio3-testes-e2e
npm install
cd ..
```

### 2. Ordem Recomendada de Execução

#### 🧪 **Exercício 1: Testes Unitários**

```bash
cd exercicio1-testes-unitarios
pytest test_calculadora.py -v
```

**Aprenda:** Conceitos fundamentais, assertions, fixtures, cobertura

#### 🔗 **Exercício 2: Testes de Integração**

```bash
cd exercicio2-testes-integracao
pytest test_servico.py -v
```

**Aprenda:** Banco de dados, mocks, fixtures complexas, fluxos completos

#### 🌐 **Exercício 3: Testes E2E**

```bash
cd exercicio3-testes-e2e
npm run cypress:run
# ou para modo interativo:
npm run cypress:open
```

**Aprenda:** Automação de browser, simulação de usuário, testes visuais

#### 🚀 **Exercício 4: CI/CD Pipeline**

```bash
cd exercicio4-ci-cd
# Linux/Mac:
./run-pipeline.sh
# Windows:
run-pipeline.bat
```

**Aprenda:** GitHub Actions, automação completa, deploy condicional

#### ⚡🔒 **Exercício 5: Performance e Segurança**

```bash
cd exercicio5-performance-seguranca
# Testes de performance:
python teste_performance_local.py
locust -f locustfile.py

# Análise de segurança:
python security_analyzer.py
```

**Aprenda:** Testes de carga, análise de vulnerabilidades, otimização

## 🛠️ Ferramentas e Tecnologias

### **Testes e Qualidade:**

- **pytest**: Framework de testes Python
- **Cypress**: Testes E2E modernos
- **Locust**: Testes de performance e carga
- **Bandit**: Análise de segurança Python
- **Safety**: Verificação de vulnerabilidades
- **Black**: Formatação automática de código
- **isort**: Organização de imports
- **Flake8**: Análise estática de código

### **CI/CD e Automação:**

- **GitHub Actions**: Pipeline de integração contínua
- **Docker**: Containerização (configurado nos workflows)
- **pytest-cov**: Relatórios de cobertura
- **JUnit**: Formato de relatórios

### **Infraestrutura:**

- **SQLite**: Banco de dados para testes
- **JSONPlaceholder**: API de teste externa
- **The Internet (Herokuapp)**: Site para testes E2E

## 📚 Conceitos Abordados

### **🧪 Testes Unitários (Exercício 1)**

- Arrange-Act-Assert pattern
- Fixtures e setup/teardown
- Parametrização de testes
- Cobertura de código
- Tratamento de exceções
- Casos limite (edge cases)

### **🔗 Testes de Integração (Exercício 2)**

- Integração com banco de dados
- Mocking de APIs externas
- Fixtures complexas
- Transações e rollback
- Testes de fluxo completo
- Isolamento de testes

### **🌐 Testes E2E (Exercício 3)**

- Automação de browser
- Page Object Model
- Comandos customizados
- Interceptação de requisições
- Screenshots e vídeos
- Testes cross-browser
- Acessibilidade

### **🚀 CI/CD (Exercício 4)**

- Workflows automatizados
- Matriz de testes
- Ambientes de deploy
- Artefatos e relatórios
- Notificações
- Deploy condicional
- Validação de PRs

### **⚡🔒 Performance e Segurança (Exercício 5)**

- Testes de carga
- Análise de throughput
- Tempos de resposta
- Vulnerabilidades de código
- Análise estática
- Dependências seguras
- Relatórios de segurança

## 🎓 Resultados de Aprendizado

Ao completar todos os exercícios, você será capaz de:

### **Técnico:**

- ✅ Escrever testes unitários eficazes
- ✅ Implementar testes de integração robustos
- ✅ Automatizar testes E2E completos
- ✅ Configurar pipelines CI/CD profissionais
- ✅ Realizar análises de performance
- ✅ Identificar vulnerabilidades de segurança
- ✅ Integrar qualidade no processo de desenvolvimento

### **Conceitual:**

- ✅ Compreender a pirâmide de testes
- ✅ Aplicar TDD/BDD quando apropriado
- ✅ Implementar shift-left testing
- ✅ Configurar feedback loops rápidos
- ✅ Balancear velocidade vs. qualidade
- ✅ Monitorar métricas de qualidade

## 📊 Métricas de Sucesso

Cada exercício inclui métricas claras:

- **Cobertura de código**: >90% nos testes unitários
- **Tempo de execução**: <5min para suite completa
- **Taxa de sucesso**: >95% nos testes E2E
- **Performance**: <200ms para 95% das requisições
- **Segurança**: 0 vulnerabilidades HIGH/CRITICAL

## 🤝 Contribuição e Extensão

### **Extensões Sugeridas:**

- Adicionar testes de mutação
- Implementar visual regression testing
- Configurar monitoring em produção
- Adicionar chaos engineering
- Implementar feature toggles

### **Integrações Adicionais:**

- SonarQube para qualidade
- Datadog para monitoring
- Slack para notificações
- JIRA para tracking
- Confluence para documentação

## 🆘 Solução de Problemas

### **Problemas Comuns:**

#### Python/pytest:

```bash
# Instalar dependências
pip install -r requirements.txt

# Problemas de import
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

#### Node.js/Cypress:

```bash
# Limpar cache
npm ci
npx cypress verify
```

#### Permissões (Linux/Mac):

```bash
chmod +x run-pipeline.sh
```

## 🎉 Próximos Passos

Após completar os exercícios:

1. **Aplique em projetos reais**
2. **Configure em repositórios da equipe**
3. **Crie templates reutilizáveis**
4. **Treine outros desenvolvedores**
5. **Monitore métricas de qualidade**
6. **Iterativamente melhore os processos**

---

**💡 Dica:** Execute os exercícios na ordem sugerida, mas sinta-se livre para revisitar e experimentar diferentes configurações. A prática constante é a chave para dominar testes automatizados!

**🎯 Meta:** Ao final, você terá um toolkit completo de testes automatizados que pode ser aplicado em qualquer projeto Python/JavaScript moderno.
